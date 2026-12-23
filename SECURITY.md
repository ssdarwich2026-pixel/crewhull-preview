# Security — CrewHull

**Don't trust us. Verify us.** This page separates what is true of this
preview today from what is designed or still owed. If a claim here and
the repository ever disagree, the claim is the bug — report it.

## This preview today

- There is no live CrewHull service behind this repository, no account
  to create, and no telemetry in the preview material. Reading or
  copying these documents sends nothing to CrewHull.
- The demo (`demo.py`) makes no network calls, installs nothing, and
  changes nothing on your machine. Run it offline and check.
- Do not paste passwords, one-time codes, account numbers, or private
  personal information into an issue. Whatever you write in an issue is
  public — visible to anyone under the hosting platform's own rules.
- This is a shadow preview, not a live product. Do not rely on it to
  protect real accounts, money, or work. Signing, hardware testing,
  legal review of the licence draft, and blind proof are still owed,
  and a known safety-classifier defect remains (see [STATUS.md](STATUS.md)).

## Design intent for a future live release

CrewHull is designed so the crew lives on a machine the owner controls:

- **Cage by design.** Assistants get least-privilege seats. Risky
  actions — spending, credentials/sign-ins, deletions, legal/tax/
  banking, publishing — park at RED gates for the owner's approval.
  Credentials are closed to assistants and belong in the owner's own
  password manager or secure vault, never in chat, issues, or files.
- **Local-first, no telemetry by default.** Your data stays on your
  computer. Any future network contact must be listed — host, why, and
  how to turn it off — before it ships, with a network-monitor test
  you can run yourself. Offline mode must keep working.
- **Updates never silent.** Changelog and diff shown, owner opts in,
  versions pinned, rollback available. Nothing swaps underneath you.
- **Receipts.** Release hashes, published with each release so you
  can verify a download before running it, signed releases with a
  published key fingerprint, an SBOM (dependency list) per release,
  and per-release vulnerability scans are gates before any paid launch: designed,
  not yet demonstrated end to end, and labelled as such until they are.
- **Audit log you own.** Exportable any time. One command stops
  CrewHull; uninstall exports your data first.

That is design intent, not a security guarantee. Labels in [STATUS.md](STATUS.md)
(DESIGNED / BUILT / TESTED / EARNED) govern what is actually proven.

## Reporting a concern

Open an issue describing the problem in general terms — what kind of
issue, where in the material, and how it could be misused — **without**
including secrets, credentials, or anyone's private information.
Anything that would require a risky fix parks as RED for the owner
rather than being auto-applied (see [CONTRIBUTING.md](CONTRIBUTING.md)). A dedicated
private disclosure channel and bug-bounty terms are planned before any
paid launch and will be published here when they exist; until then the
issue route above is the honest one.

## Honest limits

Known limits and the earned-vs-modelled scoreboard live in [STATUS.md](STATUS.md)
and [RANKINGS.md](RANKINGS.md). Mistakes are preserved, not deleted.
