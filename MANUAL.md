# CrewHull Manual — Preview Concept

This manual describes how CrewHull is **meant** to work. This is a shadow
preview, not a live product. There is no finished installer to download
here, and nothing in this manual is a promise that a live release exists
or will work on a particular machine.

## 1. Honest status first

- **Election logic, in shadow: PASS — 144/150**, with **56/56** packaged tests (53 original + 3 trust-boundary regressions) in
  the first suite and **59/59** in a fresh re-verifier suite.
- **Live product: FAIL — not ready.** A known **RED defect** remains,
  part of the apprentice crew is still a **stub** (placeholder, not a
  finished worker), and **signing, hardware testing, and blind proof**
  are still owed.

Read everything below as a design concept that has passed shadow tests
for its election logic, not as instructions for a shipping product.

## 2. The install concept

The planned install is a fit check, not a one-size dump:

1. **Check the machine.** The installer concept looks at available disk,
   memory (RAM), operating system, and — for the largest size — whether
   a large external drive and a big-memory host are present.
2. **Recommend a size.** Based on that check, it auto-recommends
   **Thin**, **Hybrid**, or **Fat**.
3. **You elect.** You make the final choice and can override the
   recommendation within what your hardware can carry.
4. **Change later.** The election can be changed later. Changing size is
   designed to keep your cards, memory, and work — you should not lose
   your setup by moving between sizes.

One product, one licence idea, three sizes. The size is about how much
of the crew and its material lives on your machine, not about buying
three different products.

## 3. The sizes: Thin, Hybrid, Fat (and Lite)

| Size | Disk | Memory (RAM) | What it means |
|---|---|---|---|
| **Lite** | about **2 GB** | modest | The smallest footprint: core cards and light help only. |
| **Thin** | **5–20 GB** | **8–16 GB** | A working crew on a normal machine, leaning on outside help where needed. |
| **Hybrid** | **5–20 GB** | **8–16 GB** | More of the crew and memory local, still sized for a normal machine. |
| **Fat** | **1 TB drive** | **128 / 256 GB** | The full local brain-in-a-box shape. Needs the big drive and a big-memory host. |

Notes:

- Thin and Hybrid share the same headline hardware band
  (5–20 GB disk, 8–16 GB RAM); they differ in how much runs locally
  versus how much is fetched or assisted from elsewhere.
- **Fat is greyed out** when the machine does not have the 1 TB drive
  and big-memory host. That is a safety rail, not a sales trick: offering
  Fat on hardware that cannot carry it would strand the customer.
- These figures are preview planning targets. A live release would need
  hardware testing on real machines before any figure is a guarantee.

## 4. Operating system targets

Planned targets for a future live release:

- **Windows 11**
- **macOS on Apple Silicon**
- **Linux on x86**
- **Oracle ARM** (cloud ARM machines)
- **Raspberry Pi ARM**
- **Mac Intel** (older Intel Macs)

Deferred — not planned for a first live release:

- **ChromeOS**
- **Phones** (as the main host)
- **Windows ARM**

"Target" means designed for and intended to be tested. It does not mean
tested, signed, or supported today. Signing and hardware proof are still
owed (see §1).

## 5. RED gates: the owner taps

Some actions are never automatic. They park and wait for the **owner's
tap** — an explicit yes from the person who owns the machine and the
account. These are called **RED gates**:

- **Spending money** — purchases, subscriptions, paid upgrades.
- **Credentials and sign-ins** — passwords, one-time codes, account
  creation, phone verification.
- **Deletions** — removing files, accounts, or work.
- **Legal, tax, and banking** — filings, payments, contracts, anything
  with legal effect.
- **Publishing** — posting or uploading publicly, outside any lane the
  owner has pre-authorized in writing.

A tournament can recommend a RED action. It can never approve its own
RED action. If in doubt, the item parks as RED and waits. That pause is
a feature: it is how a fast crew stays a safe crew.

## 6. Electing tournaments: how choices get made

When there is more than one sensible way to do something, CrewHull does
not just pick the first idea. It runs a small **electing tournament**:

1. **Name the hindrance.** What is actually blocking progress?
2. **Frame the question.** One clear question the tournament must answer.
3. **Enter options.** At least one real challenger to the obvious answer,
   plus the status quo (doing nothing / keeping what exists).
4. **Score out of 150.** Options are graded on the same scale so the
   owner can see why one won, not just that it won.
5. **Crown a champion.** The best-scoring option wins, with its reasons
   (the WHY) written down, and honest dissent kept on the record.
6. **Verify separately.** The maker is not the checker. A different
   assistant verifies the result before it counts as done.

Small questions get a small round. Big questions get more rounds. A
question that has already been answered and logged does not need to be
re-run — the logged answer, with its reasons, is reused.

## 7. Making it happen: routing, verification, escalation

Once a champion is crowned, the work moves through three lanes:

- **Routing.** The job is split into checkable steps and routed to the
  assistants best suited to each step. Work that needs a specialist goes
  to that specialist; simple work stays simple.
- **Verification.** Each finished step is checked by someone other than
  its maker: does it match the champion plan, does the proof actually
  show it working, are the limits respected? A claim of "done" without
  proof is not done.
- **Escalation.** If a step fails, stalls, or touches a RED gate, it
  escalates instead of improvising: back to a tournament for a new
  champion, or parked for the owner's tap. Failures are kept on the
  record as data points, not quietly deleted — the crew learns from the
  miss and fixes the pipeline forward.

## 8. Limits — what CrewHull does not do

- **It is not live.** This preview cannot be installed for real work,
  and the live shape currently fails its own bar (RED defect, apprentice
  stub, signing/hardware/blind proof owed).
- **It does not spend, sign in, delete, file, or publish on its own.**
  Those are RED gates (§5).
- **It is not a professional.** No legal, tax, medical, or financial
  advice. It can help you prepare questions for a professional; it does
  not replace one.
- **It does not guarantee outcomes.** Tournament scores are a disciplined
  way to compare options, not a promise that the champion will succeed.
  Shadow test passes are not live proof.
- **Deferred platforms stay deferred.** ChromeOS, phones as host, and
  Windows ARM are not first-release targets (§4).
- **Fat needs real hardware.** Without the 1 TB drive and 128/256 GB
  RAM host, Fat is not offered (§3).

## 9. Pricing idea (reserved)

Planned, not for sale in this preview: **CrewHull 2.0 free-but-earned**
(grandfathered free under its licence, never crippled to sell the
paid version); **CrewHull 3.0 the first paid release — one-time fee,
no subscription, founder $49 / standard $149, updates free for
2 years from purchase.** Commercial use would require a paid
CrewHull licence; see [LICENSE](LICENSE).
Use and borrow — not own: ownership, the CrewHull name, and all
rights not expressly granted stay with the CrewHull rights holder,
and a founder-lock claim is a price lock only.

## Known limit: Fat drive verification

Fat eligibility requires a **verified** Brick drive. A caller merely
asserting that a drive is present is not enough: unverified drives are
greyed out with a plain reason in this preview. Native removable-drive
detection for macOS/Windows belongs to the future installer layer and
fails closed here; Fat election is never an attestation or payment gate.
