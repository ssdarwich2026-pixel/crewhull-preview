"""Fit-check + recommendation + customer election (public preview).

One CrewHull product / one licence. The installer fit-checks the customer's
machine (RAM, free disk, OS/arch, Brick drive presence), auto-recommends
Thin / Hybrid / Fat, and the customer elects -- including overriding the
recommendation. Fat is greyed out, with a plain reason, without a ~1TB
Brick drive AND a big-RAM host (128GB class = one teacher, 256GB class =
both). Election is changeable later (upgrade/downgrade) with no lost
cards/memory/work: switching backs up everything it touches, hash-checks
the whole instance tree, and rolls the switch back on any mismatch.

Units: every size here is decimal GB (1GB = 1e9 bytes), and RAM gates use
class tolerance, because a marketed 8GB machine reports ~7.6GiB and a
128/256GB host reports ~125/250GiB -- real machines must not be greyed
by a units bug.

Honest scope: $0 shadow test rig. No apprentice core is resident (stub),
no teacher brain is resident, RED classifier has a known paraphrase defect,
code signing / real test hardware / blind proof are still owed.
Nothing here is live or publish-ready. Stdlib only, no network probes:
connectivity is passed in by the caller/installer, and a Brick drive is
only believed after removable-device + Brick label/manifest verification
-- never guessed, never fooled by an internal-disk folder.
"""
import hashlib, json, math, os, pathlib, platform, re, shutil, tempfile
from dataclasses import dataclass, asdict

from .upgrade import to_thin, to_hybrid, to_fat
from .config import read_config

MODES = ("thin", "hybrid", "fat")

# Launch compatibility matrix, after alias normalization.
# ChromeOS / phone native / Windows ARM / BSD deferred to signed updates.
SUPPORTED = {
    "windows": {"x86_64"},
    "macos": {"arm64", "x86_64"},
    "linux": {"x86_64", "arm64"},
}
OS_ALIASES = {"darwin": "macos", "mac": "macos", "mac os": "macos",
              "macos": "macos", "osx": "macos", "os x": "macos",
              "win32": "windows", "win": "windows", "windows": "windows",
              "linux": "linux"}
ARCH_ALIASES = {"x86_64": "x86_64", "x86-64": "x86_64", "amd64": "x86_64",
                "x64": "x86_64", "intel64": "x86_64",
                "arm64": "arm64", "aarch64": "arm64"}

# Disk/RAM specs: Thin/Hybrid 5-20GB disk, 8-16GB RAM
# class; Lite BYO-model variant 2GB disk. Fat lives on the 1TB Brick drive.
# RAM gates are class floors, not exact marketed numbers (see module doc).
LITE_DISK_GB = 2
STANDARD_DISK_GB = 5
MIN_RAM_GB = 8
MIN_RAM_CLASS_GB = 7.5          # an 8GB-class machine, however reported
FAT_MIN_RAM_GB = 128            # one teacher resident
FAT_MIN_RAM_CLASS_GB = 120      # a 128GB-class host, however reported
FAT_BOTH_TEACHERS_RAM_GB = 256
FAT_BOTH_TEACHERS_CLASS_GB = 240  # a 256GB-class host, however reported
FAT_MIN_DRIVE_GB = 900          # a "1TB" drive, allowing formatting overhead

MODE_BLURB = {
    "thin": "Runs on your computer, works offline. Hard questions wait in line honestly.",
    "hybrid": "Same as Thin, plus a phone line to the locker teachers for hard questions. Best for most people.",
    "fat": "Big-memory offline version on the 1TB Brick drive. Pro power, needs a big-memory host.",
}
MODE_SIZE = {
    "thin": "about 5-20GB of disk (Lite bring-your-own-model: about 2GB)",
    "hybrid": "about 5-20GB of disk, same as Thin",
    "fat": "about 500GB on the external 1TB Brick drive, not your internal disk",
}

SHADOW_LABEL = ("Shadow test rig: apprentice/teacher seats are stubs. "
                "Not live, not publish-ready.")


class ElectionError(ValueError):
    """Plain-language refusal: greyed election, invalid spec, corrupt
    config, or a switch that failed its preservation check (rolled back)."""


def _validate_number(name, value, *, allow_zero):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ElectionError(
            f"We couldn't read your computer's {name} ({value!r}). "
            "CrewHull needs a plain number there -- nothing was changed.")
    value = float(value)
    if not math.isfinite(value) or value < 0 or (value == 0 and not allow_zero) \
            or value > 1_000_000:
        raise ElectionError(
            f"Your computer reported an impossible {name} ({value:g}GB). "
            "CrewHull won't guess from that -- nothing was changed.")
    return value


@dataclass
class PitchSpec:
    ram_gb: float
    free_disk_gb: float
    os_name: str            # windows | macos | linux | chromeos | ...
    arch: str               # x86_64 | amd64 | arm64 | aarch64 | ...
    connected: bool = True
    brick_drive_present: bool = False
    brick_drive_gb: float = 0
    brick_drive_verified: bool = False  # set only by verify_brick_drive()

    def __post_init__(self):
        # Invalid specs raise plainly here, at the boundary, so NaN/Inf/
        # negative/junk can never slip through a `<` gate into Fat.
        self.ram_gb = _validate_number("memory size", self.ram_gb, allow_zero=False)
        self.free_disk_gb = _validate_number("free disk", self.free_disk_gb, allow_zero=True)
        self.brick_drive_gb = _validate_number("Brick drive size", self.brick_drive_gb, allow_zero=True)
        for name in ("os_name", "arch"):
            value = getattr(self, name)
            if not isinstance(value, str) or not value.strip():
                raise ElectionError(
                    f"We couldn't tell your computer's {name} ({value!r}). "
                    "CrewHull won't guess -- nothing was changed.")
        for name in ("connected", "brick_drive_present", "brick_drive_verified"):
            if not isinstance(getattr(self, name), bool):
                raise ElectionError(
                    f"Your computer reported a confusing {name} value "
                    f"({getattr(self, name)!r}). Nothing was changed.")

    def normalized(self):
        os_key = self.os_name.strip().lower()
        arch_key = self.arch.strip().lower()
        return PitchSpec(
            self.ram_gb, self.free_disk_gb,
            OS_ALIASES.get(os_key, os_key),
            ARCH_ALIASES.get(arch_key, arch_key),
            self.connected, self.brick_drive_present, self.brick_drive_gb,
            self.brick_drive_verified)


def fit_check(spec):
    """Return eligibility per mode, greyed reasons, and the recommendation.

    Pure function of the spec -- no probing, no network -- so the installer
    (or a test) supplies the measured machine facts.
    """
    if not isinstance(spec, PitchSpec):
        raise ElectionError("CrewHull needs your computer's measured facts "
                            "before it can recommend a version. Nothing was changed.")
    s = spec.normalized()
    modes = {m: {"eligible": True, "greyed_reasons": [], "notes": []} for m in MODES}

    def grey(mode, reason):
        modes[mode]["eligible"] = False
        modes[mode]["greyed_reasons"].append(reason)

    # --- OS / arch gate (applies to every mode) ---
    if s.os_name not in SUPPORTED or s.arch not in SUPPORTED.get(s.os_name, set()):
        reason = (f"CrewHull doesn't run on {s.os_name}/{s.arch} yet. "
                  "Launch systems are Windows, Mac, and Linux; "
                  "ChromeOS and phones come later by update.")
        for m in MODES:
            grey(m, reason)

    # --- RAM / disk gates for Thin + Hybrid (RAM = class floor) ---
    lite_only = False
    if s.ram_gb < MIN_RAM_CLASS_GB:
        reason = (f"Your computer has about {s.ram_gb:g}GB of memory. "
                  f"CrewHull needs an {MIN_RAM_GB}GB-class computer to run well.")
        grey("thin", reason)
        grey("hybrid", reason)
    if s.free_disk_gb < LITE_DISK_GB:
        reason = (f"Only {s.free_disk_gb:g}GB of disk is free. "
                  f"Even the Lite version needs about {LITE_DISK_GB}GB free.")
        grey("thin", reason)
        grey("hybrid", reason)
    elif s.free_disk_gb < STANDARD_DISK_GB:
        lite_only = True
        grey("hybrid",
             f"Only {s.free_disk_gb:g}GB of disk is free. Hybrid needs about "
             f"{STANDARD_DISK_GB}-20GB. Thin Lite (bring your own model, "
             f"about {LITE_DISK_GB}GB) fits.")
        modes["thin"]["notes"].append(
            "Lite bring-your-own-model size: about 2GB, because disk is tight.")

    # --- Hybrid needs a connection for the locker line ---
    if not s.connected:
        grey("hybrid",
             "You're offline. Hybrid phones the locker teachers for hard "
             "questions, so it needs internet. Thin works fully offline; "
             "you can switch to Hybrid later when you're connected.")

    # --- Fat gates: 1TB Brick drive AND big-RAM host (class floors) ---
    if not s.brick_drive_present:
        grey("fat", "No verified 1TB Brick drive is plugged in. Fat lives on that drive.")
    elif not s.brick_drive_verified:
        # Trust boundary: a caller asserting present=True is not proof.
        # Fat is eligible only after verify_brick_drive() has confirmed a
        # removable device carrying a Brick label/manifest.
        grey("fat", "The plugged-in drive is not verified as a Brick drive "
                    "yet -- drive not verified. Fat needs a verified 1TB "
                    "Brick drive before it can be picked.")
    elif s.brick_drive_gb < FAT_MIN_DRIVE_GB:
        grey("fat",
             f"The plugged-in drive is {s.brick_drive_gb:g}GB. "
             "Fat needs the 1TB Brick drive.")
    if s.ram_gb < FAT_MIN_RAM_CLASS_GB:
        grey("fat",
             f"Your computer has about {s.ram_gb:g}GB of memory. Fat needs a "
             f"big-memory host: {FAT_MIN_RAM_GB}GB-class for one teacher, "
             f"{FAT_BOTH_TEACHERS_RAM_GB}GB-class for both.")
    elif s.ram_gb < FAT_BOTH_TEACHERS_CLASS_GB:
        modes["fat"]["notes"].append(
            "128GB-class host: one teacher resident at a time.")
    else:
        modes["fat"]["notes"].append(
            "256GB-class host: both teachers can be resident.")

    # --- Recommendation: Hybrid for most connected normal laptops,
    #     Thin for offline/small, Fat only when offline + Fat-eligible
    #     (a connected Fat-eligible host still gets Hybrid recommended;
    #     Fat stays electable as an override). ---
    if modes["hybrid"]["eligible"]:
        recommended, why = "hybrid", "Connected normal computer: Hybrid is best for most people."
    elif not s.connected and modes["fat"]["eligible"]:
        recommended, why = "fat", "Offline with a Brick drive and big-memory host: Fat gives full offline power."
    elif modes["thin"]["eligible"]:
        recommended = "thin"
        why = ("Offline or tight on space: Thin runs fully on your computer."
               if not s.connected or lite_only else
               "Thin fits your computer best right now.")
    elif modes["fat"]["eligible"]:
        recommended, why = "fat", "Fat is the version your setup can run."
    else:
        recommended, why = None, "No version fits this computer yet -- see the reasons below."

    return {
        "spec": asdict(s),
        "modes": modes,
        "recommended": recommended,
        "recommendation_why": why,
        "lite_only": lite_only,
        "one_licence": True,
    }


def elect(spec, choice=None):
    """Customer election. choice=None accepts the recommendation;
    any other eligible mode is an override. Greyed modes raise
    ElectionError with the plain reason -- never a silent substitution."""
    fit = fit_check(spec)
    if choice is None:
        choice = fit["recommended"]
        if choice is None:
            raise ElectionError(fit["recommendation_why"])
    if not isinstance(choice, str):
        raise ElectionError(
            f"'{choice!r}' isn't a CrewHull version. Pick thin, hybrid, or fat.")
    choice = choice.strip().lower()
    if choice not in MODES:
        raise ElectionError(f"'{choice}' isn't a CrewHull version. Pick thin, hybrid, or fat.")
    if not fit["modes"][choice]["eligible"]:
        raise ElectionError(
            f"{choice.capitalize()} can't run on this computer yet: "
            + " ".join(fit["modes"][choice]["greyed_reasons"]))
    return {
        "elected": choice,
        "recommended": fit["recommended"],
        "override": choice != fit["recommended"],
        "fit": fit,
    }


# --- Applying / switching an election on an instance -----------------------
# Everything already in the instance tree is customer property. A switch
# may only change config.json/election.json plus the layer files listed
# here, and any pre-existing copy of those is backed up first -- never
# silently overwritten. Any other change rolls the whole switch back.
TOUCHED_BY_MODE = {
    "thin": (),
    "hybrid": ("sauce_topup.jsonl",),
    "fat": ("sauce_topup.jsonl",
            "drive/fat_sauce_extra.jsonl",
            "drive/cards_fat_extra.jsonl",
            "drive/TEACHER-SEAT-STUB.md",
            "drive/drive-manifest.json"),
}
SWITCH_OWNED = ("config.json", "election.json")


def _tree_hashes(instance_dir):
    d = pathlib.Path(instance_dir)
    hashes = {}
    if not d.exists():
        return hashes
    for root, dirs, files in os.walk(d):
        dirs.sort()
        for name in sorted(files):
            p = pathlib.Path(root) / name
            rel = str(p.relative_to(d))
            if p.is_symlink():
                hashes[rel] = "link:" + os.readlink(p)
            else:
                hashes[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return hashes


def _backup_touched(d, mode, before):
    """Preserve pre-existing copies of every file the switch will touch."""
    backups = []
    for rel in TOUCHED_BY_MODE[mode]:
        if rel not in before:
            continue
        src = d / rel
        digest = before[rel]
        dest_rel = rel + ".customer-backup"
        if dest_rel in before and before[dest_rel] != digest:
            dest_rel = f"{rel}.customer-backup-{digest[:8]}"
        n = 2
        while dest_rel in before and before[dest_rel] != digest:
            dest_rel = f"{rel}.customer-backup-{digest[:8]}-{n}"
            n += 1
        if dest_rel not in before:
            dest = d / dest_rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dest)
        backups.append({"original": rel, "backup": dest_rel, "sha256": digest})
    return backups


def _rollback(d, snapshot_dir, existed_before):
    """Restore the instance tree byte-for-byte to its pre-switch state."""
    if d.exists():
        shutil.rmtree(d)
    if existed_before:
        shutil.copytree(snapshot_dir, d, symlinks=True)


def _read_previous_mode(d):
    if not (d / "config.json").exists():
        return None
    try:
        cfg = read_config(d)
    except (OSError, ValueError) as exc:  # JSONDecodeError is a ValueError
        raise ElectionError(
            "Your CrewHull settings file is damaged, so we stopped before "
            "changing anything. Your cards, memory, and work are untouched.") from exc
    if not isinstance(cfg, dict) or not isinstance(cfg.get("mode"), str):
        raise ElectionError(
            "Your CrewHull settings file doesn't look right, so we stopped "
            "before changing anything. Your cards, memory, and work are untouched.")
    return cfg["mode"]


def apply_election(instance_dir, spec, choice=None):
    """Elect (or re-elect / switch) a mode on an instance.

    The election is validated before anything is created or changed -- a
    refused election leaves no instance directory behind. Switching backs
    up every file it touches, hash-checks the whole tree, and rolls back
    to the exact pre-switch state on any mismatch.
    """
    if not isinstance(instance_dir, (str, os.PathLike)):
        raise ElectionError("CrewHull needs a folder to install into. Nothing was changed.")
    d = pathlib.Path(instance_dir)
    if d.resolve() in (pathlib.Path("/"), pathlib.Path.home()):
        raise ElectionError("That folder is too important to install into. Nothing was changed.")
    result = elect(spec, choice)          # validate first: no mkdir on refusal
    if d.exists() and not d.is_dir():
        raise ElectionError("That install spot is a file, not a folder. Nothing was changed.")
    previous = _read_previous_mode(d) if d.exists() else None
    existed_before = d.exists()
    before = _tree_hashes(d)

    with tempfile.TemporaryDirectory(prefix="crewhull-election-") as td:
        snapshot = pathlib.Path(td) / "instance"
        if existed_before:
            shutil.copytree(d, snapshot, symlinks=True)
        try:
            d.mkdir(parents=True, exist_ok=True)
            backups = _backup_touched(d, result["elected"], before)
            switch = {"thin": to_thin, "hybrid": to_hybrid,
                      "fat": to_fat}[result["elected"]](d)
            after = _tree_hashes(d)
            problems = []
            backup_hashes = {b["backup"]: b["sha256"] for b in backups}
            for rel, digest in before.items():
                if rel in SWITCH_OWNED:
                    continue
                if rel in TOUCHED_BY_MODE[result["elected"]]:
                    kept = after.get(rel) == digest or any(
                        after.get(b["backup"]) == digest
                        for b in backups if b["original"] == rel)
                    if not kept:
                        problems.append(rel)
                elif after.get(rel) != digest:
                    problems.append(rel)
            for rel, digest in backup_hashes.items():
                if after.get(rel) != digest:
                    problems.append(rel)
            if _read_previous_mode(d) != result["elected"]:
                problems.append("config.json")
            if problems:
                raise ElectionError(
                    "The version switch touched files it shouldn't have ("
                    + ", ".join(sorted(set(problems)))
                    + "), so we put everything back exactly as it was. "
                    "Your cards, memory, and work are untouched.")
            record = {
                "elected": result["elected"],
                "recommended": result["recommended"],
                "override": result["override"],
                "previous_mode": previous,
                "spec": result["fit"]["spec"],
                "preserved_files": sorted(
                    rel for rel in before if rel not in SWITCH_OWNED),
                "preserved_backups": backups,
                "preserved_hashes_match": True,
                "rollback_on_failure": True,
                "one_licence": True,
                "changeable_later": True,
            }
            (d / "election.json").write_text(json.dumps(record, indent=1) + "\n")
        except ElectionError:
            _rollback(d, snapshot, existed_before)
            raise
        except Exception as exc:
            _rollback(d, snapshot, existed_before)
            raise ElectionError(
                "The version switch hit a snag, so we put everything back "
                "exactly as it was. Your cards, memory, and work are "
                "untouched.") from exc
    return {**record, "switch": switch}


def render_election_screen(spec):
    """Plain-language election screen copy (text mock, no GUI framework)."""
    fit = fit_check(spec)
    s = fit["spec"]
    lines = [
        "CrewHull -- one licence, you pick the version for your computer.",
        SHADOW_LABEL,
        f"Your computer: about {s['ram_gb']:g}GB memory, {s['free_disk_gb']:g}GB disk free, "
        f"{s['os_name']} ({s['arch']}), "
        + ("online." if s["connected"] else "offline."),
        "",
    ]
    for mode in MODES:
        info = fit["modes"][mode]
        star = "  <-- recommended for you" if fit["recommended"] == mode else ""
        if info["eligible"]:
            lines.append(f"[ ] {mode.capitalize()} -- {MODE_BLURB[mode]}{star}")
            lines.append(f"    Uses {MODE_SIZE[mode]}.")
            for note in info["notes"]:
                lines.append(f"    {note}")
        else:
            lines.append(f"[greyed out] {mode.capitalize()} -- {MODE_BLURB[mode]}")
            for reason in info["greyed_reasons"]:
                lines.append(f"    Why not: {reason}")
    lines += ["", fit["recommendation_why"]]
    if fit["recommended"] is None:
        lines.append("Nothing to pick on this computer yet. Free up space, "
                     "plug in the Brick drive, or try another computer -- "
                     "then run this check again.")
    else:
        lines.append("You can change your pick later, up or down. "
                     "Your cards, memory, and work stay put either way.")
    return "\n".join(lines) + "\n"


# --- Brick drive verification: removable device + label/manifest ----------
BRICK_MANIFEST_NAMES = ("BRICK-MANIFEST.json", ".crewhull-brick.json")
BRICK_LABEL_PREFIX = "CREWHULL-BRICK"


def _brick_manifest_ok(root):
    for name in BRICK_MANIFEST_NAMES:
        p = pathlib.Path(root) / name
        if not p.is_file():
            continue
        try:
            data = json.loads(p.read_text())
        except (OSError, ValueError):
            return False
        if not isinstance(data, dict):
            return False
        labelled = isinstance(data.get("label"), str) and \
            data["label"].strip().upper().startswith(BRICK_LABEL_PREFIX)
        flagged = data.get("crewhull_brick") is True or data.get("brick_drive") is True
        return labelled and flagged
    return False


def _mount_for(path, mounts_text=None):
    """(device, mountpoint) for the longest matching mount, or (None, None)."""
    if mounts_text is None:
        try:
            mounts_text = pathlib.Path("/proc/mounts").read_text()
        except OSError:
            return None, None
    target = str(pathlib.Path(path).resolve())
    best = (None, None)
    for line in mounts_text.splitlines():
        parts = line.split()
        if len(parts) < 2:
            continue
        device, mountpoint = parts[0], parts[1].replace("\\040", " ")
        if target == mountpoint or target.startswith(mountpoint.rstrip("/") + "/"):
            if best[1] is None or len(mountpoint) > len(best[1]):
                best = (device, mountpoint)
    return best


def _is_removable_device(device):
    """Linux sysfs removable/USB check. Fail closed when unknown: an
    internal disk, a tmpfs, or an unrecognized device is never a Brick."""
    if not device or not device.startswith("/dev/"):
        return False
    name = pathlib.Path(device).name
    parents = [name]
    m = re.match(r"^(nvme\d+n\d+)p\d+$", name) or re.match(r"^(mmcblk\d+)p\d+$", name) \
        or re.match(r"^([a-z]+)\d+$", name)
    if m:
        parents.append(m.group(1))
    for parent in parents:
        block = pathlib.Path("/sys/class/block") / parent
        try:
            if (block / "removable").read_text().strip() == "1":
                return True
        except OSError:
            continue
        try:
            if "/usb" in str(block.resolve()):
                return True
        except OSError:
            continue
    return False


def verify_brick_drive(path, removable_checker=None, mounts_text=None):
    """(present, size_gb). Present only if the path sits on a removable/
    external device AND carries a Brick label/manifest at the drive root
    (or the supplied path). An internal-disk folder never counts, however
    big its filesystem or however convincing its manifest. The removable
    checker is injectable for tests/installer platforms; default is the
    Linux sysfs check, fail-closed elsewhere."""
    p = pathlib.Path(path)
    if not p.is_dir():
        return False, 0.0
    device, mountpoint = _mount_for(p, mounts_text)
    if removable_checker is not None:
        removable = bool(removable_checker(device, mountpoint))
    else:
        removable = _is_removable_device(device)
    if not removable:
        return False, 0.0
    roots = [p] + ([pathlib.Path(mountpoint)] if mountpoint else [])
    if not any(_brick_manifest_ok(root) for root in roots):
        return False, 0.0
    return True, shutil.disk_usage(p).total / 1e9


def detect_pitch(connected=True, brick_drive_path=None, disk_path=".",
                 _removable_checker=None, _mounts_text=None):
    """Best-effort local detection for the real installer. No network probe:
    connectivity is supplied by the caller. RAM is decimal GB to match the
    gates. A Brick drive counts only from an explicit path that passes
    removable-device + label/manifest verification -- never guessed."""
    ram_gb = 0.0
    try:
        for line in pathlib.Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemTotal:"):
                ram_gb = int(line.split()[1]) * 1024 / 1e9  # KiB -> decimal GB
                break
    except (OSError, ValueError, IndexError):
        pass
    if not ram_gb:
        try:
            ram_gb = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9
        except (ValueError, OSError, AttributeError):
            ram_gb = 0.0
    free_disk_gb = shutil.disk_usage(disk_path).free / 1e9
    drive_present, drive_gb, drive_verified = False, 0.0, False
    if brick_drive_path:
        drive_present, drive_gb = verify_brick_drive(
            brick_drive_path, removable_checker=_removable_checker,
            mounts_text=_mounts_text)
        drive_verified = drive_present
    return PitchSpec(
        ram_gb=round(ram_gb, 1), free_disk_gb=round(free_disk_gb, 1),
        os_name=platform.system(), arch=platform.machine(),
        connected=connected, brick_drive_present=drive_present,
        brick_drive_gb=round(drive_gb, 1), brick_drive_verified=drive_verified)
