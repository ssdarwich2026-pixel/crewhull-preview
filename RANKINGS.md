# Rankings — Two Boards, Two Rulers

> **Status: public preview / shadow assessment. Not a live benchmark, not a
> third-party certification, and not a claim of proven superiority.**
> Scores below are internal assessment scores on a 150-point scale, plus —
> separately — a raw-IQ sub-score out of 45. Entries marked **modelled** or
> **design** are projections from design documents and modelling, not
> measurements of a running, hosted system. Nothing here should be read as
> "live", "shipped", or "independently verified" unless a row explicitly
> says it is running today — and even then it is our own assessment, not an
> external audit.

## How to read this page (read this first)

There are **two different boards** below, and they measure **different
things**. They use the same 150-point scale shape, but they are **not the
same ruler** and must **never be merged, averaged, or directly subtracted**
from each other:

1. **Board 1 — AI systems:** how capable the *whole working system* is
   (models + crew/assistants + memory/ledger + routing + verification +
   autonomy), as assessed today or, where marked, as modelled.
2. **Board 2 — Chipmakers / compute platforms:** how strong the
   *underlying compute platform* is (silicon, accelerators, and the
   platform around them), as assessed today or, where marked, as modelled.

A system can rank first on Board 1 while its own compute platform ranks
last on Board 2. That is not a contradiction — it is the whole point, and
it is explained in [The flip](#the-flip-1-system-last-chipmaker) below.

Separately, **raw IQ** is a sub-score out of 45 for the underlying model
reasoning alone. It is a third, narrower ruler. Do not add it to either
board.

### Labels used

- **Running today / assessed** — our internal assessment of something that
  exists and runs now. Still our assessment, not an external benchmark.
- **Modelled (~)** — a projection. The `~` means "approximately, by
  modelling". It has not been measured live at that score.
- **Design score** — scored from the design as written, before hosting and
  blind proof. A design score is a claim to be tested, not a result.

---

## Board 1 — AI systems (out of 150)

Whole-system capability, in rank order:

| Rank | System | Score /150 | Basis |
|---:|---|---:|---|
| 1 | **Our running system** | **116** | Running today, internal assessment |
| 2 | Claude Ultra | 114 | Assessed |
| 3 | Gemini Ultra | 113 | Assessed |
| 4 | ChatGPT Pro | 113 | Assessed |
| 5 | Muse Maximum | 112 | Assessed |
| 6 | Hybrid | ~112 | **Modelled** — not measured live |
| 7 | Kimi Ultra | 111 | Assessed |
| 8 | Fat | ~110 | **Modelled** — not measured live |
| 9 | Perplexity Max | 107 | Assessed |
| 10 | Grok Ultra | 106 | Assessed |
| 11 | Thin | ~102 | **Modelled** — not measured live |
| 12 | Copilot | 99 | Assessed |
| 13 | Wick alone | 96 | Assessed (single agent, no crew system around it) |
| 14 | Open-source brains alone | 95 | Assessed (models alone, no crew system around them) |

**Uncertainty: ±3–4 points.** 116 vs 114 is inside that uncertainty
and is **not a claim CrewHull beats Claude Ultra**; do not quote the
table that way. These boards are separate from any pricing or
founder-lock terms, which live in FOUNDER-LOCK.md.

**Thin / Hybrid / Fat** are the three fit modes of the one CrewHull
product (see README): the installer fit-checks the customer's machine and
recommends a mode; the customer elects or overrides. Their scores here are
**modelled**, because the full hosted configurations have not yet been
blind-proven at those numbers. Fat in particular requires a large-RAM
host and a 1 TB drive; without that hardware it is not available, and its
~110 must not be quoted as a shipping result.

**Wick alone (96)** and **open-source brains alone (95)** are deliberately
on this board: they show what a single strong agent / a raw open model
scores *without* the crew, ledger, routing, and verification system around
it. The gap between 96 and 116 is the system's contribution, on our own
assessment — not the model getting smarter.

### Raw IQ (separate ruler, out of 45)

| Group | Raw IQ /45 |
|---|---:|
| The giants (frontier proprietary models) | 40–41 |
| Ours (the models inside our system) | 34–35 |

**The giants keep the raw-IQ crown.** On pure model reasoning, the
frontier models score higher than the models we run. Our Board 1 position
does not come from out-reasoning them model-for-model; it comes from the
system around the models — many assistants, a persistent ledger/memory,
routing, and verification. Anyone quoting this page must keep that
distinction: **system score ≠ raw IQ**, and the two rulers must not be
merged.

---

## Board 2 — Chipmakers / compute platforms (out of 150)

Underlying compute-platform strength, in rank order. **This is a different
ruler from Board 1.**

| Rank | Chipmaker / platform | Score /150 | Basis |
|---:|---|---:|---|
| 1 | Nvidia | 119 | Assessed |
| 2 | Google | 105.2 | Assessed |
| 3 | AMD | 103.8 | Assessed |
| 4 | K17 | 100.5 | **Modelled** — design projection, not silicon in hand |
| 5 | Microsoft | 95.8 | Assessed |
| 6 | Amazon | 91.2 | Assessed |
| 7 | K16 | 89.2 | **Modelled** — design projection, not silicon in hand |
| 8 | Intel | 81.5 | Assessed |
| 9 | **Us today** | **61.5** | Running today, internal assessment |

**K16 and K17 are modelled/design entries**, not chips anyone can buy or
benchmark today. Their scores describe where the design is projected to
land if built as specified; they are not measured silicon results and must
never be presented as such.

**"Us today" (61.5, last)** is honest: on raw compute platform strength we
are far behind every major chipmaker. We do not fabricate frontier
silicon, and this board does not pretend otherwise.

---

## The flip: top of our system board, last chipmaker

Put the two boards side by side and the picture flips:

- **Board 1 (systems): we score 116 on our own internal assessment,
  inside a 112–116 top cluster (±3–4 uncertainty)** — ahead of Claude Ultra (114) on that ruler,
  Gemini Ultra and ChatGPT Pro (113), and Muse Maximum (112).
- **Board 2 (chipmakers): we are last** — 61.5, behind Intel (81.5) and
  far behind Nvidia (119).

The Board 1 gap at the top (116 vs 114) is inside the stated
uncertainty and is **not** a claim that CrewHull beats Claude Ultra
or any other named system; do not quote it that way. The owner
decided on 2026-12-23 that these boards stay with this softened
uncertainty wording.

Both can be true at once because the boards measure different things.
Board 2 measures the engine block; Board 1 measures the whole vehicle,
crew, map, and pit discipline included. Our advantage, on our own
assessment, is architectural — orchestration, memory/ledger, routing, and
verification wrapped around models whose raw IQ (34–35/45) is *below* the
giants' (40–41/45). On this internal assessment, a strong system around modest
compute scores ahead of stronger silicon with a thinner system
around it. That is our rubric's judgement, not a benchmark result. That is a
claim about system design, not about chips, and it remains subject to
blind proof (see Limits).

### What pairing our system with stronger compute would model to

Because the system and the compute platform are separable, we also model
what happens when our system layer runs on someone else's stronger
platform. **All three figures below are modelled, not measured live:**

| Pairing (modelled) | Modelled score /150 |
|---|---:|
| AMD + us | 118.5 |
| Google + us | 116.2 |
| Nvidia B200 + K16 | 132.5 |

Read these carefully:

- **AMD + us (~118.5, modelled)** and **Google + us (~116.2, modelled)**
  project our system layer on those platforms. They are not benchmarks,
  not partnerships, and not endorsements by AMD or Google. No such
  arrangement is claimed.
- **B200 + K16 (~132.5, modelled)** pairs Nvidia's B200-class compute with
  our modelled K16 design. It is a design projection stacked on a design
  projection: K16 is not built silicon, and 132.5 has never been measured.
  It shows headroom in the model, nothing more.
- None of these numbers may be quoted without the word **modelled**.

---

## Limits and honest caveats

- **Internal assessment, not external proof.** These scores are our own
  graded assessments. No independent body has certified them, and no
  standard public benchmark is being reported here.
- **Modelled ≠ live.** Every `~` score and every K16/K17, Thin, Hybrid,
  Fat, and pairing figure is a projection. The hosted, blind-proven result
  may land higher or lower; until blind runs pass, modelled scores are
  targets, not results.
- **Shadow status.** Parts of the system run in shadow/preview. A shadow
  component does not count as a live capability, and this page does not
  claim it does.
- **Never merge the rulers.** Board 1, Board 2, and raw IQ /45 measure
  different things. Adding, averaging, or ranking across them produces a
  meaningless number.
- **Names are for comparison only.** Third-party product and company names
  appear solely to locate our assessment relative to well-known systems
  and platforms. No affiliation, partnership, or endorsement is claimed or
  implied.
- **Scores move.** As blind proof, hosting, and hardware change, these
  numbers will be revised — including downwards if the evidence says so.

## One-line summary

**116 as a system on our internal assessment (112–116 top cluster,
±3–4), last as a chipmaker (61.5), behind on raw IQ
(34–35 vs the giants' 40–41) — the system, not the silicon or the raw
model, is the claimed edge, and the modelled figures are projections
awaiting blind proof.**
