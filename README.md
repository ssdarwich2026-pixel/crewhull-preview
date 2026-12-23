# CrewHull — Public Preview

Your crew. Your computer. One licence, no seat fees.

CrewHull is a preview of an idea: a crew of small, specialized assistants
that lives on a computer you control, helps you choose how to do a job,
does the work in steps you can check, and asks you before anything risky.

This repository is a **shadow preview**. It is for reading, learning, and
evaluation. It is **not** a live product you can buy, install for real
work, or rely on today.

## What this preview is

- A plain-language look at how CrewHull is meant to work.
- A manual describing the install concept and the size choices
  (Thin / Hybrid / Fat) — see [MANUAL.md](MANUAL.md).
- A draft, source-available preview license — see [LICENSE](LICENSE).
- A place to ask structured questions and suggest improvements — see
  [CONTRIBUTING.md](CONTRIBUTING.md).

## What this preview is not

- **Not a live product.** There is no finished installer, no support
  promise, and no guarantee that anything here runs on your machine.
- **Not a hosted service.** Nothing here sends your work to a CrewHull
  cloud, because no such live service is offered in this preview.
- **Not legal, tax, medical, or financial advice.** Nothing here replaces
  a qualified professional.
- **Not open source under MIT or a similar permissive license.** See the
  draft preview license for what is and is not allowed.

## Honest status

We would rather tell you plainly where things stand than oversell them.

- **Election logic, in shadow: PASS — 144/150.**
  The part that checks a machine and recommends Thin, Hybrid, or Fat
  passed its shadow tests: **56/56** in the packaged suites (53 original + 3 trust-boundary regressions) and **59/59** in a
  fresh re-verifier suite.
- **Live product: FAIL — not ready.**
  A known **RED defect** remains, part of the apprentice crew is still a
  **stub** (a placeholder, not a finished worker), and **signing,
  hardware testing, and blind proof** are still owed before any live
  release could be considered.

"Shadow" means tested off to the side, on copies and test cases — not
proven live, on real customer machines, doing real work. A shadow pass
is a good sign. It is not the same as a finished product.

## The idea in one page

1. **Fit check.** An installer concept checks your machine (memory, disk,
   operating system) and recommends a size: Thin, Hybrid, or Fat.
2. **You elect.** The recommendation is advice, not a lock. You choose,
   and you can change your choice later without losing your cards,
   memory, or work. Fat is only offered when the hardware can carry it.
3. **Electing tournaments.** When there are competing ways to do a job,
   the crew runs a small, scored tournament (out of 150) instead of
   guessing. The champion option wins, with its reasons written down.
4. **Making it happen.** The champion is routed to the right assistants,
   the work is done in checkable steps, a different checker verifies it,
   and anything risky parks for the owner's tap (see "RED gates" in the
   manual).

## Pricing idea (reserved, not for sale here)

The planned shape, reserved for a future paid release, is a **one-time
fee, no subscription**: **founder $49 / standard $149**, with **updates
free for 2 years**. Nothing is for sale in this preview, and those terms
are not an offer you can accept today.

## Privacy in short

This preview does not collect your data. See [SECURITY.md](SECURITY.md).

## Questions and contributions

Use the structured question template in
`.github/ISSUE_TEMPLATE/rondo-question.md` so a hindrance becomes a
clear question, scored options, a champion, and a verified fix — with
risky (RED) items parked for the owner instead of auto-applied.

Known limit: Fat requires a verified Brick drive — merely asserting a
drive is present greys Fat out in this preview. See MANUAL.md.
