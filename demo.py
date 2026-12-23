#!/usr/bin/env python3
"""CrewHull Public Preview -- runnable DEMO (shadow, not a live crew).

One command:  python3 demo.py

What this really does, on your machine, with no network, no sign-in,
and no model download (Python standard library only):

1. Fit-check: reads your real memory / free disk / OS / architecture
   and runs the preview's Thin / Hybrid / Fat election logic.
   Fat is greyed out, with the reason, unless a verified 1TB drive
   and a big-memory host are present. Nothing is installed and
   nothing on your machine is changed.
2. Sample tournament + cache reuse, on the bundled synthetic sample
   cards in data/: cards are fingerprinted, a second lookup is
   served from the verified cache, and the cards are scored by a
   small printed rubric so you can see a champion picked with its
   reasons. This demonstrates the mechanism only -- it is not AI
   doing real work, and the scores are the rubric's, not a
   capability measurement.

What is NOT included: no trained child model, no teacher, no live
crew, no hosted service, and no real work is performed. Labels:
DESIGNED / BUILT / TESTED / EARNED are printed at the end; nothing
in this preview is EARNED yet. See STATUS.md.
"""
import argparse
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from brick.election import (  # noqa: E402
    ElectionError, PitchSpec, detect_pitch, elect, render_election_screen,
)

LABELS = [
    ("Fit-check + Thin/Hybrid/Fat election", "BUILT, shadow-tested"),
    ("Deterministic router", "BUILT, not yet tested in the pilot"),
    ("Verified cache", "BUILT, not yet tested in the pilot"),
    ("Child model", "DESIGNED; training package built, untrained"),
    ("Teacher escalation", "DESIGNED only; not included here"),
    ("Productivity multiplier claim", "DESIGNED target; claim PENDING"),
    ("Anything EARNED by independent proof", "Nothing yet"),
]

# Transparent demo rubric: points for words that signal checkable work.
RUBRIC = {"checkable": 40, "steps": 30, "reviews": 30, "plan": 20,
          "writing": 10, "sample": 0}


def load_sample_cards():
    cards = []
    for path in sorted((ROOT / "data").glob("*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                card = json.loads(line)
                card["_file"] = path.name
                cards.append(card)
    return cards


def fingerprint(card):
    payload = json.dumps(
        {k: card[k] for k in sorted(card) if not k.startswith("_")},
        sort_keys=True).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def cache_demo(cards):
    """Store each card by fingerprint, then re-look-up and verify."""
    cache = {}
    for card in cards:
        cache[fingerprint(card)] = card
    hits = 0
    for card in cards:
        fp = fingerprint(card)
        served = cache.get(fp)
        if served is not None and fingerprint(served) == fp:
            hits += 1
    return hits, len(cards)


def tournament_demo(cards):
    scored = []
    for card in cards:
        text = (card.get("title", "") + " " + card.get("body", "")).lower()
        reasons = [(word, pts) for word, pts in RUBRIC.items()
                   if pts and word in text]
        scored.append((sum(p for _, p in reasons), card, reasons))
    scored.sort(key=lambda item: (-item[0], item[1].get("id", "")))
    return scored


def build_spec(args):
    if args.ram_gb is not None or args.free_disk_gb is not None \
            or args.os_name or args.arch:
        detected = detect_pitch(connected=not args.offline,
                                disk_path=str(ROOT))
        return PitchSpec(
            ram_gb=args.ram_gb if args.ram_gb is not None else detected.ram_gb,
            free_disk_gb=(args.free_disk_gb if args.free_disk_gb is not None
                          else detected.free_disk_gb),
            os_name=args.os_name or detected.os_name,
            arch=args.arch or detected.arch,
            connected=not args.offline)
    return detect_pitch(connected=not args.offline, disk_path=str(ROOT))


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="CrewHull Public Preview demo (shadow, offline).")
    parser.add_argument("--offline", action="store_true",
                        help="treat this machine as offline "
                             "(connectivity is never probed)")
    parser.add_argument("--choice", choices=("thin", "hybrid", "fat"),
                        help="elect this mode instead of the recommendation")
    parser.add_argument("--ram-gb", type=float,
                        help="override detected memory (GB)")
    parser.add_argument("--free-disk-gb", type=float,
                        help="override detected free disk (GB)")
    parser.add_argument("--os", dest="os_name",
                        help="override detected OS (windows/macos/linux)")
    parser.add_argument("--arch", help="override detected architecture")
    args = parser.parse_args(argv)

    print("CrewHull -- Public Preview DEMO (shadow, not a live crew)")
    print("Your crew. Your computer. One licence, no seat fees.")
    print("No network, no sign-in, no model download, nothing installed,")
    print("nothing on your machine is changed by this demo.")
    if not args.offline:
        print("Connectivity is not probed: assuming online for the "
              "recommendation (rerun with --offline to see that case).")
    print()

    try:
        spec = build_spec(args)
        print(render_election_screen(spec), end="")
        result = elect(spec, args.choice)
        print(f"\nDemo election: {result['elected'].capitalize()}"
              + (" (your override)" if result["override"]
                 else " (the recommendation)")
              + ". In the full product you could change this later "
                "without losing cards, memory, or work.")
    except ElectionError as exc:
        # Fail closed, plainly: a greyed or unreadable machine is a
        # result, not a crash to hide.
        print(f"Fit-check result: {exc}")
        print("No mode was elected. That is the fail-closed behaviour "
              "working as designed.")

    cards = load_sample_cards()
    print(f"\nSample cards: {len(cards)} synthetic preview cards loaded "
          "from data/ (placeholder content, not a real crew).")
    hits, total = cache_demo(cards)
    print(f"Verified cache demo: {hits}/{total} second lookups served "
          "from cache and fingerprint-verified.")
    print("Sample tournament (printed rubric, mechanism demo only):")
    for score, card, reasons in tournament_demo(cards):
        why = ", ".join(f"{w} +{p}" for w, p in reasons) or "no rubric hits"
        print(f"  {score:3d}  {card.get('title', card.get('id', '?'))}  ({why})")
    champion = tournament_demo(cards)[0]
    print(f"Champion on this rubric: "
          f"{champion[1].get('title', champion[1].get('id'))} "
          f"({champion[0]} points). Illustrative only -- not a "
          "capability measurement.")

    print("\nHonest labels (DESIGNED / BUILT / TESTED / EARNED):")
    for name, label in LABELS:
        print(f"  {name}: {label}")
    print("\nNot included: no trained child, no teacher, no live crew, "
          "no hosted service, no real work performed.")
    print("Demo code word: preview-evaluator-2026 "
          "(a proof-you-ran-it step for a founder-lock claim; "
          "see FOUNDER-LOCK.md -- it is not a secret or a password).")
    print("See STATUS.md for the full status and what proof is still owed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
