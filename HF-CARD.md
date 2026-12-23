---
license: other
license_name: crewhull-custom-draft
license_link: LICENSE
language:
  - en
tags:
  - agent-system
  - multi-agent
  - assistants
  - orchestration
  - crew
  - ledger
  - routing
  - verification
  - system-card
  - shadow
  - preview
pipeline_tag: text-generation
library_name: crewhull
---

# CrewHull — Public Preview

Your crew. Your computer. One licence, no seat fees.

> **Preview / shadow card.** This card mirrors the repository README
> summary, specifications, rankings, licence draft, and shadow limits for
> Hugging Face. It describes a **system** (models + assistants + ledger +
> routing + verification), not a single downloadable model weight. No
> weights are published with this card, nothing here is a live hosted
> service, and modelled/design scores are labelled as such throughout.
> The licence is **custom and still in draft** (`license: other` above) —
> see [Licence](#licence-draft). Rights in this preview are granted only
> as stated in LICENSE (personal, evaluation, and noncommercial use;
> sharing of unmodified copies with the licence attached). This card
> grants no additional rights.

## Summary

CrewHull is **one product with one licence**: a crew of specialised
assistants wrapped around capable models, with a persistent
ledger/memory, routing between assistants, and verification before work
is accepted. The installer **fit-checks the customer's machine** (RAM,
disk, OS), **auto-recommends** one of three fit modes — **Thin, Hybrid,
or Fat** — and the **customer elects or overrides** that recommendation.
The election can be changed later with no lost cards, memory, or work.

The claimed edge is the system, not the silicon and not raw model IQ:
on our own internal assessment the running system scores **116/150**,
while the models inside it score **34–35/45 raw IQ** against the frontier
giants' **40–41/45**, and our compute platform scores **61.5/150 — last**
on the chipmaker board. The 116 vs 114 top-of-board gap is inside
the stated uncertainty and is **not** a claim that CrewHull beats
Claude Ultra or any other named system; do not quote it that way.
Full boards and caveats: [Rankings](#rankings)
below and `RANKINGS.md` in the repository.

## Specifications

| Item | Specification |
|---|---|
| Product shape | One product, one licence; three installer fit modes |
| Fit modes | **Thin** (lightest footprint) · **Hybrid** (split local/hosted) · **Fat** (largest local footprint) |
| Installer behaviour | Fit-checks RAM / disk / OS → auto-recommends Thin, Hybrid, or Fat → customer elects or overrides |
| Fat requirements | Greyed out unless a **1 TB drive** and a **big-RAM host** are present |
| Mode switching | Election changeable later; no lost cards, memory, or work |
| System components | Models + specialised assistants + persistent ledger/memory + routing + verification (producer ≠ verifier) |
| Pricing shape | 2.0 planned free-but-earned; 3.0 planned first paid release, one-time fee, no subscription, updates free 2 years from purchase (see README / licence draft for current terms) |
| Weights | **None published with this card.** This is a system card, not a weight release |
| Ownership | Use and borrow — not own. Copyright and CrewHull name retained by the rights holder; no trademark grant; commercial/resale/hosted use requires a paid licence. Crown jewels (real cards, ledger, sealed tests, teacher brains, judgement) are not in this preview; sample data is synthetic |
| Status | Public Preview update 2026-12-23 / shadow. Runnable offline demo (`python3 demo.py`); first pilot blocked at a memory gate, not run; nothing EARNED; multiplier claim PENDING. Not a live hosted service; see STATUS.md and [Shadow limits](#shadow-limits) |

Specifications above mirror the README summary. Where the README and this
card ever differ, the README in the repository governs and this card
should be corrected to match it.

## Rankings

Internal assessment scores out of 150, plus raw IQ out of 45 as a
**separate ruler**. Entries marked **modelled** are projections, not
measurements. **Never merge the two boards or the raw-IQ ruler** — they
measure different things. Full explanation, including the flip and the
modelled pairings, is in `RANKINGS.md`.

### Board 1 — AI systems (/150)

| Rank | System | Score /150 | Basis |
|---:|---|---:|---|
| 1 | **Our running system** | **116** | Running today, internal assessment |
| 2 | Claude Ultra | 114 | Assessed |
| 3 | Gemini Ultra | 113 | Assessed |
| 4 | ChatGPT Pro | 113 | Assessed |
| 5 | Muse Maximum | 112 | Assessed |
| 6 | Hybrid | ~112 | **Modelled** |
| 7 | Kimi Ultra | 111 | Assessed |
| 8 | Fat | ~110 | **Modelled** |
| 9 | Perplexity Max | 107 | Assessed |
| 10 | Grok Ultra | 106 | Assessed |
| 11 | Thin | ~102 | **Modelled** |
| 12 | Copilot | 99 | Assessed |
| 13 | Wick alone | 96 | Assessed |
| 14 | Open-source brains alone | 95 | Assessed |

**Uncertainty: ±3–4 points.** 116 vs 114 is inside that uncertainty
and is not a claim CrewHull beats Claude Ultra; do not quote the
table that way. Boards are separate from pricing/founder terms.

**Raw IQ (separate ruler, /45):** giants **40–41** vs ours **34–35**.
The giants keep the raw-IQ crown; the system score does not come from
out-reasoning them model-for-model.

### Board 2 — Chipmakers / compute platforms (/150)

| Rank | Chipmaker / platform | Score /150 | Basis |
|---:|---|---:|---|
| 1 | Nvidia | 119 | Assessed |
| 2 | Google | 105.2 | Assessed |
| 3 | AMD | 103.8 | Assessed |
| 4 | K17 | 100.5 | **Modelled** |
| 5 | Microsoft | 95.8 | Assessed |
| 6 | Amazon | 91.2 | Assessed |
| 7 | K16 | 89.2 | **Modelled** |
| 8 | Intel | 81.5 | Assessed |
| 9 | **Us today** | **61.5** | Running today, internal assessment |

### The flip

**#1 system, last chipmaker** (116 vs 114 at the top is inside the
stated uncertainty — not a claim CrewHull beats Claude Ultra or any
other named system; do not quote it that way). Board 1 measures the
whole working system;
Board 2 measures the compute platform underneath it. Our assessed
advantage is architectural (assistants, ledger, routing, verification)
around models with lower raw IQ, running on a weak compute platform.
Modelled pairings of our system layer with stronger compute — **all
modelled, none measured live, no partnership or endorsement claimed**:
**AMD + us 118.5**, **Google + us 116.2**, **Nvidia B200 + K16 132.5**
(K16 itself is a modelled design, not built silicon).

## Licence (draft)

- Hugging Face frontmatter declares **`license: other`** with
  `license_name: crewhull-custom-draft`, because the licence is a
  **custom draft**, not a standard open-source licence.
- The draft licence text lives in the repository as `LICENSE`
  (see `license_link` in the frontmatter). Rights in this preview are
  granted only as stated in LICENSE (personal, evaluation, and
  noncommercial use; sharing of unmodified copies with the licence
  attached). This card grants no additional rights.
- Product shape under the draft: one product / one licence, one-time fee,
  no subscription, updates free up to 2 years. Final terms are whatever
  the published licence says, not this summary.
- Third-party names on this card are for comparison only. No affiliation,
  partnership, or endorsement is claimed or implied.

## Shadow limits

- **Shadow / preview, not live.** Parts of the system run in shadow or
  preview. Shadow components are not live capabilities and are not
  claimed as such.
- **Modelled ≠ measured.** Thin (~102), Hybrid (~112), Fat (~110),
  K16 (89.2), K17 (100.5), and every pairing figure (118.5 / 116.2 /
  132.5) are modelled/design projections awaiting hosting and blind
  proof. They may land higher or lower.
- **Internal assessment only.** Scores are our own graded assessments,
  not third-party benchmarks or certifications.
- **No weights, no hosted endpoint** are provided by this card. There is
  nothing to download or call from here.
- **Hardware honesty.** Fat mode requires a 1 TB drive and a big-RAM
  host and is greyed out without them; the ~110 Fat score must not be
  quoted as available on ordinary hardware.
- **Rulers stay separate.** System /150, chipmaker /150, and raw IQ /45
  must never be merged, averaged, or ranked against each other.
- **Scores will move** as blind proof and hardware change — including
  downwards if the evidence says so.

## Intended use and out-of-scope use

- **Intended:** evaluation of the system design, the fit-mode installer
  concept, and the rankings methodology as presented in the repository.
- **Out of scope:** treating modelled scores as benchmark results;
  quoting any `~` figure without the word "modelled"; assuming any
  licence grant beyond LICENSE; assuming a live service, hosted endpoint, or
  downloadable weights exist.

## Citation

Cite the repository README and `RANKINGS.md` as the source documents;
this card is a mirror for Hugging Face and should not be cited as an
independent benchmark.
