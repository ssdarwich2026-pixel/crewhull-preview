"""Mode config -- one package, three bodies. Version = flags + payload.

thin:   offline local only; hard cases queue honestly. network_on=False.
hybrid: thin + locker escalation (preview: SIMULATED vs local locker
        folder, no network/sign-ins) + top-up content.
fat:    thin + drive folder simulating the 1TB Brick drive (local dir),
        larger content slice, air_gap=True (network off), teacher seat
        STUB -- no teacher brain resident.

Honest scope: shadow preview. No live circuit, federation, or teacher
connection is claimed or present in this package.
"""
import json, pathlib

RC_LABELS = {
    "thin": "offline local (escalation queued honestly; no live circuit)",
    "hybrid": "local plus locker line (preview circuit SIMULATED locally; no live connection claimed)",
    "fat": "offline drive vault (full snapshot on drive, air-gap; no live circuit until reconnect/update)",
}

MODES = {
    "thin":   {"locker_line": False, "drive": False, "air_gap": False, "network_on": False,
               "rc_maturity": "rc_lite_apprentice", "rc_live_circuit": False},
    "hybrid": {"locker_line": True,  "drive": False, "air_gap": False, "network_on": False,
               "locker_simulated_local": True,
               "rc_maturity": "full_mature_rc", "rc_live_circuit": "simulated_in_preview"},
    "fat":    {"locker_line": False, "drive": True,  "air_gap": True,  "network_on": False,
               "teacher_seat": "STUB - no teacher brain resident",
               "rc_maturity": "rc_offline_vault", "rc_live_circuit": False},
}

def write_config(instance_dir, mode):
    if mode not in MODES: raise ValueError(f"bad mode {mode}")
    cfg = {"mode": mode, "rc_label": RC_LABELS[mode],
           "version": "crewhull-public-preview-shadow", **MODES[mode]}
    p = pathlib.Path(instance_dir) / "config.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(cfg, indent=1) + "\n")
    return cfg

def read_config(instance_dir):
    return json.loads((pathlib.Path(instance_dir) / "config.json").read_text())
