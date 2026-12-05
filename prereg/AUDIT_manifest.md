# Manifest — every file, where it came from, what changed

Package: `lefttosolve-audit` (external distribution, English as the working language).

Provenance classes:

- **[A]** copied unchanged from a verified internal artefact.
- **[B]** copied and **edited** (changes listed).
- **[C]** newly written for this distribution.
- **[D]** generated from internal records with **field-level cleaning**.

| File | Class | Origin | Changes |
|---|---|---|---|
| `README.md` | [C] | — | new: two-profile framing, executive table, rejected metrics, cross-corpus table |
| `REPORT.md` | [C] | internal Russian final report | written in English; all numbers unchanged |
| `PROTOCOL.md` | [C] | internal protocol notes | rewritten as a measurement protocol |
| `verification_steps.md` | [C] | — | new: acceptance criterion per number |
| `prereg/PREREG_lts0..3,2c,2ce,2ce2` | [A] | internal pre-registrations | none — no internal identifiers present |
| `prereg/PREREG_lts2ce3.md`, `PREREG_lts3.md` | [D] | internal pre-registrations | internal hosts, home paths and credential-file references replaced by placeholders; **both hashes in `REDACTION_NOTE.md`** |
| `prereg/PREREG_lts4_close.md`, `PREREG_XAUDIT*` | [A] | internal pre-registrations | none |
| `reports/ru/*.md` | [D] | internal Russian phase reports | internal hosts, paths and drive letters → placeholders; content otherwise unchanged |
| `data/passport_v2.json` | [D] | internal v2 passport | contains both profiles; no infrastructure fields |
| `data/ci_audit.json`, `ci_throughput.json`, `ci_batch.json` | [D] | internal CI probe output | run ids and actor logins retained (public GitHub data); no host fields |
| `data/review_independence.json` | [D] | internal independence probe | commit logins retained (public); no private addresses |
| `data/offdiag_66.json` | [D] | internal off-diagonal extract | per-record fields as shipped; includes the DL4c.4 correction note |
| `data/m2_connectivity.json` | [D] | internal M2 recomputation | module-level aggregation only |
| `data/l0_analysis.json` | [D] | internal census output | no host fields |
| `data/measurements.json` | [D] | internal OEIS measurements | author names retained (public OEIS data) |
| `data/exec_stats.json` | [D] | internal kernel pilot summary | no infrastructure fields |
| `data/matrix.json` | [D] | internal instrument matrix | aggregate cells; per-record disagreements removed for size |
| `scripts/*.py` | [D] | internal scripts | interpreter paths → placeholders; credential-file name → placeholder; `py_compile` verified |
| `CITATION.cff`, `NOTICE`, `LICENSE`, `.gitignore` | [C]/[A] | new / copied | — |

## Discrepancies recorded rather than smoothed

1. **88 vs 66.** The phase-L1 report's prose says 88 in two places while its own table sums to 66.
   Recomputation from shipped artefacts gives 66. The L1 report is left unedited; the correction is
   carried in `data/offdiag_66.json` and in `REPORT.md` (`DL4c.4`).
2. **`matrix.json` ships aggregate cells only.** The 4,502 per-record disagreements were ~1.2 MB
   and are not included; every aggregate they support is present. This is a size decision, stated
   here because it is a reduction of the shipped record.
3. **`<INTERNAL_CORPUS>` (3.3 GB) is not shipped.** Mathlib-side connectivity is reported
   as an aggregate (`m2_connectivity.json`) with the unit note; the source file stays internal.
4. **No sampling in the outcome census.** All 32,519 records were parsed; the 100-record CI sample
   and the 20-record kernel pilot are the only samples, both pre-registered with `seed = 42`.

## Not included, and why

- **The platform's source corpus** — not redistributed; aggregated audit output only.
- **Embedding caches (`.npy`)** — ~43 MiB, regenerable, not needed to check any number.
- **`/api/solved` raw body (13.6 MB)** — the L0 aggregate and per-record extracts suffice.
- **Full CI logs** — not obtainable (403, `DL4c.1`).
