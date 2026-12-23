"""Upgrade / downgrade — add layers, never reinstall, never lose sauce/cards.
thin -> hybrid: flip locker flag + sauce top-up copy; cards untouched.
hybrid -> fat:  import drive folder (simulated 1TB Brick) hash-verified.
fat/hybrid -> thin: flip back; sauce hot slice + cards stay (plain JSONL).
"""
import hashlib, json, pathlib, shutil
from .config import write_config, read_config

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

def sha_file(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def cards_hash():
    return sha_file(DATA / "cards_thin.jsonl")

def to_hybrid(instance_dir):
    d = pathlib.Path(instance_dir); before = cards_hash()
    shutil.copyfile(DATA / "hybrid_topup.jsonl", d / "sauce_topup.jsonl")
    cfg = write_config(d, "hybrid")
    return {"mode": "hybrid", "config": cfg, "cards_hash_before": before,
            "cards_hash_after": cards_hash(), "cards_untouched": before == cards_hash(),
            "topup_sha256": sha_file(d / "sauce_topup.jsonl"),
            "topup_matches_source": sha_file(d / "sauce_topup.jsonl") == sha_file(DATA / "hybrid_topup.jsonl")}

def to_fat(instance_dir):
    d = pathlib.Path(instance_dir); before = cards_hash()
    drive = d / "drive"; drive.mkdir(parents=True, exist_ok=True)
    files = {}
    for name in ("fat_sauce_extra.jsonl", "cards_fat_extra.jsonl"):
        shutil.copyfile(DATA / name, drive / name)
        files[name] = {"sha256": sha_file(drive / name),
                       "matches_source": sha_file(drive / name) == sha_file(DATA / name),
                       "bytes": (drive / name).stat().st_size}
    (drive / "TEACHER-SEAT-STUB.md").write_text(
        "# Fat drive teacher seat - STUB\n\nSimulates the 1TB Brick drive folder.\n"
        "NO teacher brain is resident, downloaded, or claimed.\n"
        "Production Fat = licence review + encrypted drive + 128/256GB host proof (owner approval).\n")
    (drive / "drive-manifest.json").write_text(json.dumps(
        {"simulated_1tb_brick": True, "files": files}, indent=1) + "\n")
    if not (d / "sauce_topup.jsonl").exists():
        shutil.copyfile(DATA / "hybrid_topup.jsonl", d / "sauce_topup.jsonl")
    cfg = write_config(d, "fat")
    return {"mode": "fat", "config": cfg, "drive_files": files,
            "cards_hash_before": before, "cards_hash_after": cards_hash(),
            "cards_untouched": before == cards_hash()}

def to_thin(instance_dir):
    d = pathlib.Path(instance_dir); before = cards_hash()
    cfg = write_config(d, "thin")  # layers stay on disk, flags off: no hostage, no loss
    return {"mode": "thin", "config": cfg, "cards_untouched": before == cards_hash(),
            "sauce_local_kept": (d / "sauce_local.jsonl").exists(),
            "answer_cache_kept": (d / "answer_cache.jsonl").exists()}
