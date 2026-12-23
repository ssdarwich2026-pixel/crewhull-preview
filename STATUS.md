# CrewHull — Public Preview status

Last updated: 2026-12-23 (Preview update; this is not a version 2.0
release, and no earned version name is claimed).

We label every component on one ladder, and a label only moves when
evidence moves it:

- **DESIGNED** — architecture exists on paper.
- **BUILT** — an implementation exists.
- **TESTED** — test results are recorded.
- **EARNED** — independent evidence proves the claimed improvement.

## Label table

| Component | Label | Evidence / limit |
|---|---|---|
| One-licence core (cards, memory, work) | DESIGNED + BUILT (preview pack) | This preview package; not a publish-ready paid installer |
| Installer fit-check + Thin/Hybrid/Fat election | BUILT, shadow-tested | Packaged tests pass (61/61 with demo tests); no customer-machine proof |
| Runnable demo (`demo.py`) | BUILT + TESTED | Standard library only, offline; synthetic sample cards only |
| Deterministic router | BUILT, not yet tested in the pilot | First pilot blocked at a memory gate, not run; routing bars unmeasured |
| Verified cache | BUILT, not yet tested in the pilot | Cache bars unmet; no cache performance figure claimed |
| Child model | DESIGNED; training package built, untrained | No trained child is included in this preview |
| Teacher escalation | DESIGNED only | No teacher is included; existing-models-only design |
| Verification + dashboard harness | BUILT + TESTED (harness leg) | Sample/empty ledgers only; no real productivity ratio |
| Recovery / checkpointing | DESIGNED | Recovery bar unmeasured |
| Parallelism | DESIGNED | Measured-throughput design only |
| Productivity multiplier | DESIGNED target, claim PENDING | See correction note below |
| Superiority over any other system or chipmaker | NOT EARNED; not claimed | Comparison boards are separate, labelled rulers |

**Nothing in this table is EARNED.** Any older wording that reads
otherwise is superseded by this page.

## Correction note (multiplier arithmetic)

An earlier internal plan multiplied five hypothetical improvement
factors. Two corrections apply, and they are recorded here rather
than quietly edited away:

1. The five factors multiply to about **2.8818×**, not the figure
   first written. **2.8777× is kept only as a defined target** —
   287.77 verified work units per 100 at equal total cost — not as a
   product of the factors and not as a measured result.
2. Overlapping improvements (routing, caching, a trained child,
   teacher escalation, recovery) must be measured in the combined
   system by sequential ablation. Hypothetical multipliers are never
   multiplied together into a claim.

The claim stays **PENDING** until blind replication at full cost
(model, verification, retries, infrastructure, and owner time)
proves or disproves it.

## First pilot status

The first combined pilot is **BLOCKED at a memory gate and has not
run**. No pilot numbers exist. Router and cache therefore stay
BUILT-not-tested until a stamped pilot result exists, favourable
or not. Failures, when they happen, are preserved and reported —
not deleted and not silently retried into a pass.

## What proof is still owed

In order: pilot run and blind scoring; harness validation; child
training only after its legal and licensing gates; blind proof of
the child against the base-plus-cache system, twice; packaging,
signing, and hardware testing; trademark clearance search before
any paid flip; external legal counsel review of the licence draft
(internal review done) before any live or paid release. A future
version name is
earned by those gates, not by a date.

## Pricing and licence

Version ladder (ratified 2026-12-23): Preview (showroom, now) →
CrewHull 2.0 free-but-earned (pilot pass + child blind proof ×2
≥1.3× over base+cache, or cache-only equivalent at the owner's
call; pilot currently BLOCKED at a memory gate; 2.0 users
grandfathered free under the 2.0 licence, never crippled to sell
3.0) → CrewHull 3.0 paid, the first paid release ($149 one-time /
$49 founder capped at 1,000, 90-day founder window from the 3.0
paid launch, updates free 2 years from purchase, 14-day refund
planned). No 2.0 release date is promised; the gate, not the
calendar, decides. Nothing is for sale in this preview, and simply
downloading it — or free 2.0 later — does not lock in founder
pricing. Preview evaluators may register a founder-lock claim under
the draft terms in [FOUNDER-LOCK.md](FOUNDER-LOCK.md) (no payment
now, no release-date guarantee, no cash value if the paid release
never launches, one per person, non-transferable; founder cap 1,000
eligible evaluators in GitHub Issue timestamp order; 90-day claim
window from the 3.0 paid-launch announcement). The licence in [LICENSE](LICENSE) is a **draft**,
source-available preview licence; it, and the founder-lock terms,
must pass external legal counsel review before any live or paid
release relies on them (internal counsel review done; external
review pending).
