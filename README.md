# CrewHull — Public Preview

Your crew. Your computer. One licence, no seat fees.

## Try the demo (one command)

Download or clone this repository, then run:

```
python3 demo.py
```

Python 3 standard library only. No network, no sign-in, no model
download, nothing installed, and nothing on your machine is changed.

The demo is real but small, and it is labelled honestly: it runs the
preview's machine fit-check and Thin / Hybrid / Fat election on your
actual computer (Fat is greyed out, with the reason, unless a verified
1TB drive and a big-memory host are present), then demonstrates the
sample tournament and verified-cache mechanisms on the bundled
synthetic sample cards. It prints the honest status labels at the end.

It is a **DEMO / shadow preview, not a live crew**. There is no trained
child model, no teacher, and no real work is performed. See
[STATUS.md](STATUS.md) for exactly what exists, what is tested, and
what proof is still owed. Useful variations: `python3 demo.py --offline`,
`python3 demo.py --choice thin`, `python3 demo.py --help`.

CrewHull is a preview of an idea: a crew of small, specialized assistants
that lives on a computer you control, helps you choose how to do a job,
does the work in steps you can check, and asks you before anything risky.

This repository is a **shadow preview**. It is for reading, learning,
evaluation, and running the demo above. It is **not** a live product you
can buy, install for real work, or rely on today.

## One CrewHull, two faces inside

There is one product, one licence, and one shared core (cards, memory,
work, safety gates, and verification rules). Two descriptions of that
same product are used internally, and they are not separate products
or prices:

- **The package face** — where it lives: a software package on your own
  computer (not physical silicon), with a fit-check that recommends
  Thin, Hybrid, or Fat for your hardware. You elect, you can override,
  and you can change later without losing cards, memory, or work.
- **The crew face** — what it does: routing work to the right
  assistants, reusing verified answers, escalating hard cases, having
  a different checker verify the result, and parking anything risky
  for the owner's approval.

## What this preview is

- A runnable demo (`demo.py`) plus its tests (`test_demo.py`).
- A plain-language look at how CrewHull is meant to work.
- A manual describing the install concept and the size choices
  (Thin / Hybrid / Fat) — see [MANUAL.md](MANUAL.md).
- An honest status page with DESIGNED / BUILT / TESTED / EARNED
  labels — see [STATUS.md](STATUS.md).
- A draft, source-available preview license — see [LICENSE](LICENSE).
- A place to ask structured questions and suggest improvements — see
  [CONTRIBUTING.md](CONTRIBUTING.md).

## Who this preview is for — and who should wait

**Get the preview if you are a builder or evaluator who wants to:**

- inspect the architecture and the safety gates before anything is sold;
- run the fit-check and demo on your own machine and see which mode
  your hardware would elect, and why the others are greyed out;
- judge the status labels and the proof plan — what is DESIGNED, BUILT,
  TESTED, or EARNED, and what evidence would change each label;
- give feedback through Issues, where a hindrance becomes a scored
  question instead of a guess;
- evaluate the draft licence terms ahead of any possible paid release.

**Wait — do not get this expecting a working AI crew today.** There is
no trained child, no teacher, and no live crew in this preview; the
demo demonstrates mechanisms on synthetic sample cards and does not do
real jobs. Nothing is for sale here, and simply downloading the
preview does not lock in any pricing — the founder lock below needs
one small registration step, and its terms are still draft.

## What this preview is not

- **Not a live product.** There is no finished installer, no support
  promise, and no guarantee that anything here does real work on your
  machine. The demo demonstrates mechanisms; it does not do your jobs.
- **Not a hosted service.** Nothing here sends your work to a CrewHull
  cloud, because no such live service is offered in this preview.
- **Not legal, tax, medical, or financial advice.** Nothing here replaces
  a qualified professional.
- **Not open source under MIT or a similar permissive license.** See the
  draft preview license for what is and is not allowed.

## Honest status

We would rather tell you plainly where things stand than oversell them.
Full table in [STATUS.md](STATUS.md); the short version:

- **Election logic, in shadow: PASS.** The part that checks a machine
  and recommends Thin, Hybrid, or Fat passed its packaged shadow tests
  (61/61 including the demo tests in this update).
- **First pilot: BLOCKED at a memory gate, not run.** The router and
  verified cache are built but not yet tested in that pilot, so no
  routing or cache performance figure is claimed.
- **Productivity multiplier: a defined target, claim PENDING.** An
  earlier internal calculation was corrected: five hypothetical factors
  multiply to about 2.8818×, and 2.8777× is kept only as a defined
  target (287.77 verified work units per 100 at equal total cost) to be
  proved or disproved by blind replication. It is not a result.
- **Nothing is EARNED yet** under our own labels, and no claim of
  beating any other system or chipmaker is made. Where comparison
  boards appear ([RANKINGS.md](RANKINGS.md)), the rulers are separate,
  labelled, and never merged.
- **Live product: not ready.** A known safety-classifier defect
  remains, parts of the crew are still stubs (placeholders, not
  finished workers), and signing, hardware testing, legal review of
  the licence draft, and blind proof are still owed before any live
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
   the crew runs a small, scored tournament instead of guessing. The
   champion option wins, with its reasons written down.
4. **Making it happen.** The champion is routed to the right assistants,
   the work is done in checkable steps, a different checker verifies it,
   and anything risky parks for the owner's approval (see "RED gates" in
   the manual).

## Pricing idea (reserved, not for sale here)

**CrewHull 2.0 is planned free** — released only when it has earned
the name (independent blind proof, published with the release), free
to use under its licence, no seat fees, no subscription. **CrewHull
3.0 is planned as the first paid release:** **$149 one-time**, one
licence, **updates free for 2 years from purchase**, 14-day refund
planned. Free 2.0 is never crippled to sell 3.0: 2.0 users are
grandfathered free under the 2.0 licence, with no retroactive charge;
3.0 must earn its price with proven new capability. Nothing is for
sale in this preview, and those terms are not an offer you can accept
today. The licence text is a draft: internal counsel review is
done, and external counsel review must clear it before any live or
paid release relies on it.

**Founder lock for preview evaluators (draft terms).** If you evaluate
this preview and register a claim while it is open — run the demo, then
open a GitHub Issue with the Founder lock claim template and the demo
code word — we intend to honour the **$49 founder price** for you at the first
paid release (planned CrewHull 3.0) — a statement of intent, not a
guarantee — instead of the $149 shelf price.
Registering a claim is not a purchase, reservation, or contract to
sell; it records eligibility for the founder price if that paid
release launches and final terms confirm it. Downloading free
CrewHull 2.0 does not by itself create founder eligibility. Founder
claims are capped at the first **1,000 eligible evaluators** in
GitHub Issue timestamp order, and must be redeemed within a
**90-day claim window** from the 3.0 paid-launch announcement. No payment now, no personal data
collected, one claim per person, non-transferable. There is **no
release-date guarantee**, and if the paid release never launches the
claim has **no cash value**. The full draft terms are in
[FOUNDER-LOCK.md](FOUNDER-LOCK.md); final terms at the paid launch
will govern.

## Ownership: use and borrow — not own

You may use and borrow this preview for personal, evaluation, and
noncommercial purposes under the preview licence. Ownership stays
with the CrewHull rights holder: no ownership is transferred to you,
no trademark or name rights are granted, and commercial, resale, or
hosted use requires a paid CrewHull licence. All other rights are
reserved. The valuable parts of CrewHull — the real crew cards,
memory and ledger, sealed tests, teacher brains, and judgement
rules — are not in this preview; the sample data here is synthetic.
Thank you for respecting the work that went into it.

## Privacy in short

This preview does not collect your data. The demo makes no network
calls. See [SECURITY.md](SECURITY.md).

## Questions and contributions

Use the structured question template in
`.github/ISSUE_TEMPLATE/rondo-question.md` so a hindrance becomes a
clear question, scored options, a champion, and a verified fix — with
risky (RED) items parked for the owner instead of auto-applied.

Known limit: Fat requires a verified 1TB drive — merely asserting a
drive is present greys Fat out in this preview. See MANUAL.md.
