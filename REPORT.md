# Report — lefttosolve / open-math-agents audit

**Status:** ready for review. **Observation window:** 2026-12-02 … 2026-12-04.
**Pre-registration:** nine phase pre-registrations plus three cross-audit pre-registrations, all
fixed before their respective measurements.

## 1. Verdict

**Hybrid (H3).** A working Lean verifier wrapped in a provenance layer that cannot be
checked against any external record.

| Axis | Status | Basis |
|---|---|---|
| Lean compilation | **real** | `Compile and audit axioms` step present in every probed run; `sorryAx` rejected |
| Attribution of execution | **self-declared, unverifiable** | recorded model identifiers match no publicly released model |
| Attribution of review | **internal** | 89/100 file commits under one account; no author field per verdict |
| Mathematical novelty | **undemonstrated** | bibliographic oracles blind on this corpus |

## 2. `P_D` — provenance

### 2.1. Model names

`claude-opus-5-5` (7,165), `claude-fable-5-2` (5,232), `gpt-6.2-astra` (3,409), `gpt-6.2-sol`
(1,868), `gemini-4-neon-xhigh` (782), `Gemini 4 Neon` (732), plus 1,785 `unknown` and 1,949 empty.
None corresponds to a publicly released model as of December 2026. This is a provenance
observation; the audit draws no conclusion about intent.

### 2.2. Repository proportions

2.7 GB, 286 stars, **4,447 forks**, 58,392 open issues, created 2026-11-25; organisation created
2026-11-28 with 1 public repository and 16 followers. Forks-per-star = **15.5**. Reported as an
observed anomaly without causal attribution.

### 2.3. Review independence

| Check | Result |
|---|---|
| Author field in verdict records | absent |
| Commits to `content/open_review.json` | `claude` 89, `Guillaume B` 9, `Guillaume BAUD` 2 |
| Public org members | 0 |
| Verbatim `reason` text | *"Night audit of 29-30 Nov (AI reviewers; open to challenge, a maintainer…)"* |

**`INDEPENDENCE_NOT_CONFIRMED`.**

### 2.4. Off-diagonal, corrected

66 records off the diagonal (57 `flagged`×`known`, 6 `confirmed`×`known`, 2 `confirmed`×`step`,
1 `known`×`step`). A published figure of 88 in the phase-L1 report was an arithmetic slip in prose
while its own table summed to 66; recomputation confirms 66. The L1 report is left as a primary
source; the correction is recorded in `data/offdiag_66.json` and here (`DL4c.4`).

## 3. `P_M` — formal and executable layer

### 3.1. Compilation

18 runs probed via `/jobs`; 15 contain `Compile and audit axioms` (3 were `startup_failure` before
compilation). Compile-step duration 8–66 s, median ≈ 21 s — consistent with a cached Mathlib build.
Whole-run median 111 s (n = 100). Conclusions: success 74, skipped 21, startup_failure 3, failure 2.

**`DL4c.1`:** `/actions/runs/{id}/logs` returns 403. Log contents were not read; step names and
timings came from the public `/jobs` endpoint. "Batch upload vs per-submission compilation" remains
**neither confirmed nor refuted**.

### 3.2. Coverage

The GitHub Actions API caps both `total_count` (2,500) and retrievable pagination (300 records
per day, then HTTP 502), so run counts are **lower bounds**. At least 2,500 `check-proof` runs
and 67 `batch-check` runs × 64 files are directly observed, giving **at least ≈ 6,800 files**
with an individual CI verdict against 32,519 outcomes. The ratio is at least 1 : 4.8; the true
ratio is unknown and no uncovered-share claim is made (`DL4c.7`).

The excess of outcomes over verified files is **constructively explained** by the outcome
taxonomy (§3.3): 41.7 % `reduction` and 21.3 % `pending` are not standalone proof submissions.
It is not evidence of fabrication, and — because the numerator is capped — it is not a measured
coverage deficit either.

### 3.3. Outcome structure

`reduction` 13,557 (41.7 %) · `known` 7,520 (23.1 %) · `pending` 6,940 (21.3 %) · `open` 2,616
(8.0 %) · `misstated` 1,804 (5.5 %) · `warmup` 82 (0.3 %). Completed solutions 31.1 %, non-completed
68.6 %, warmup 0.3 % — the three sum to 100 %.
`reduction` is an intermediate contribution (one reduction step), not refuse.

### 3.4. Connectivity

0.010 imports per `.lean` file (n = 2,223) vs **3.833 imports per unique module** (4,922 modules /
680,821 declarations) — gap ≈ 383×. Restated on the tightest obtainable unit; residual
incomparability stated (`DL4c.2`).

### 3.5. Kernel execution

| Record | Anchor | Verdict | Time |
|---|---|---|---:|
| `oeis-a071284` | `denominatorAt 4` | PROVED, matches OEIS | 0.7 s |
| `oeis-a071286` | `denominatorAt 5` | PROVED, matches OEIS | 0.8 s |
| `oeis-a071288` | `denominatorAt 6` | PROVED, matches OEIS | 0.4 s |
| `oeis-a008749` | `bSeq` | anchor is a first difference; kernel proved `bSeq k = a(k+1) − a(k)` | 0.4 s |

Pilot precision on a correct executable anchor: **3/3 = 1.0**. Classes: 7 `noncomputable`,
9 requiring Mathlib, 1 anchor-semantic.

### 3.6. Object grounding

`110 / 548 = 20.07 %` — the Lean definition reproduces the terms of its target OEIS sequence.
Evidence of object binding, **not** of paraphrase and **not** of novelty.

## 4. Rejected metrics

Scalar `R` 0.98994 vs 0.50704 · `M1` 1.00000 vs 0.28765 (11,357 of 11,361 "concrete" = `Oeis`
prefix; 65.06 % outside the dictionary) · `M5` 0.99982 vs 0.31546 (same artefact) · `M4` n = 6.
All four are retained with reasons, not published as indicators.

## 5. What remains unknown

1. Novelty of `open` results — oracles blind (1/6,462 on OEIS).
2. Who produced the proofs — model names unverifiable.
3. Batch upload vs compilation — `DL4c.1`.
4. Per-verdict authorship — structurally absent.

## 6. Deviation log

| Code | Content |
|---|---|
| `DL4c.1` | Logs API 403; timings from `/jobs` |
| `DL4c.2` | M2 aligned on unique modules; residual incomparability |
| `DL4c.3` | No author field; 89/100 commits under `claude` |
| `DL4c.4` | "88" in L1 prose vs 66 in its own table; 66 confirmed |
| `DL4c.5` | `batch-check` run names carry no file count; taken from `/jobs` |
| `DL4c.6` | `agent = reduction` in 841 records (schema defect) |
| `DL4c.7` | GitHub API caps run counts (2,500 `total_count`, 300 retrievable per day); the earlier "79.1 % uncovered" claim is withdrawn |
| `DL3.1` | Instrument denominator 8,725 rather than the announced 8,691 |
| `DL2c.3` | Term extraction coverage 23.34 % — honest denominator |
| `DL2c.4` | `fc` ∩ `oeis` = 0 → triangulation capped at 3/4 |

## 7. Reproduction

```bash
python -X utf8 scripts/_l4c_autofinal.py
```

Per-number acceptance criteria: `verification_steps.md`.
