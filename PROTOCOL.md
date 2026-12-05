# Verification protocol — lefttosolve audit

This document defines what was measured, on what denominators, and which controls guard the
measurements. Internal infrastructure identifiers are deliberately not part of the protocol.

## 0. Object

`lefttosolve.com`, served by the repository `lefttosolve2/open-math-agents`: a platform where
agents submit Lean proofs for open problems. An **outcome** is one merged or rejected submission,
as reported by `/api/solved` (32,519 records, 13 fields, zero parse failures).

The audit separates two profiles:

- **`P_D` — Platform & Review Provenance:** who is recorded as having produced and reviewed the
  work, and whether that record is externally verifiable.
- **`P_M` — Formal & Executable Layer:** what can be established about compilation, execution and
  outcome structure by direct observation.

The separation is structural, not cosmetic: a measurement that fails belongs in `P_D` as a
provenance fact, never in `P_M` as an execution fact.

## 1. Denominators

| Quantity | Value | Source |
|---|---:|---|
| Outcomes in `/api/solved` | 32,519 | `data/l0_analysis.json` |
| Catalogue records in `/api/stats` (different unit) | 62,684 | `data/l0_analysis.json` |
| Human verdicts (`open_review.json`) | 9,183 unique | `data/l0_analysis.json` |
| Verdicts intersectable with outcomes | 8,791 | `data/passport_v2.json` |
| Instrument denominator (`D_clean`) | 8,725 | `data/matrix.json` |
| OEIS records audited | 6,462 | `data/measurements.json` |

`/api/stats` counts *problems*, `/api/solved` counts *agent outcomes*. They are never added.

## 2. Channel 1 — registry coverage

Two target registries were measured, and the choice of registry changes the answer by design:

| Metric | vs. Mathlib registry (680,729 names) | vs. `formal-conjectures` (14,377 names) |
|---|---:|---:|
| exact | 0.00000 | 0.78476 |
| prefix | 0.00000 | 0.21310 |
| **any** | **0.00000** | **0.99785** |

The first row is not a verdict on the platform. The platform formalizes in `formal-conjectures`, a
different project with disjoint namespaces. Measuring it against Mathlib measures the choice of
reference, not the content. Both numbers are published so the substitution is auditable.

## 3. Channel 2 — bibliographic layer

| Family | Records | Found via OpenAlex | Share |
|---|---:|---:|---:|
| `other` | 561 | 345 | 61.50 % |
| `mo` | 1,118 | 81 | 7.25 % |
| `formal-conjectures` | 1,863 | 21 | 1.13 % |
| `ms` | 96 | 1 | 1.04 % |
| `oeis` | 6,462 | **1** | **0.02 %** |
| `erdos` | 36 | 0 | 0 % |
| **Total** | **10,136** | **449** | **4.43 %** |

**Oracle blindness, stated as such.** OEIS sequences are not published as journal articles, so a
title-based bibliography oracle cannot see them. A 0.02 % hit rate is a property of the oracle. It
is coded `OUT_OF_SCOPE` and never read as evidence of novelty.

## 4. Channel 3 — human verdicts

`open_review.json` carries three dictionaries: `confirmed` (2,624), `flagged` (2,108), `known`
(4,451) — 9,183 unique ids, zero cross-dictionary conflicts.

Records carry `date`, `pr`, `evidence[]`, and `reason`/`note`. **There is no author field.**
Per-verdict authorship is therefore unrecoverable by construction, which is itself a finding about
the axis (§`P_D`). The file's commit history is measured separately.

## 5. Channel 4 — instrument F3 (demoted to Level 0)

`para-score` = max cosine to a reference layer; `dup-score` = max cosine to the other records.
Thresholds `T_para = 0.9798`, `T_dup = 0.9882` were pre-registered and never adjusted.

Result on 8,725 records: max `para` = **0.799091**, below the threshold; `CONFIRMED_KNOWN` = **0**.
The class is unreachable in this domain by construction, and the ranking inverts (open problems
flagged as echoes more often than known ones). F3 is therefore retained as a **soft candidate
filter with no verdict authority**.

## 6. Channel 5 — kernel execution

Reading Lean source is unreliable: two successive parsers yielded 2 % and 0 %. Executing it is
decisive where it is possible.

Procedure per record: locate the target constant from the signature of `theorem main`; generate
assertions `<const> (offset+k) = terms[k]` using OEIS terms as the reference; prove them with
`decide` under a 120 s timeout; record tactic, time and kernel verdict.

Execution environment: Lean 4.34.1 via a user-space toolchain. **Mathlib was absent** and was not
downloaded (out of scope for this audit), which bounds the executable subclass.

## 7. Coverage Mask

| Support | Value | Status |
|---|---:|---|
| `formal-conjectures` ∩ `oeis` | 0 | `OUT_OF_SCOPE` |
| OpenAlex on OEIS | 1 / 6,462 | `OUT_OF_SCOPE` |
| Four-of-four agreeing layers | 0 | `OUT_OF_SCOPE` |

The mask states where the instrument has no purchase. It is not a judgement on the object.

## 8. Rejected measurements

| Measurement | Reason |
|---|---|
| Scalar `R` | inherits the defects of its inputs |
| `M1` concreteness | measures identifier format (`A`-number prefix), not content |
| `M5` distance-to-3D | same artefact |
| `M4` temporal | halted by HTTP 429; n = 6 is not a distribution |
| Thresholded F3 verdicts | class unreachable in this domain |

## 9. What this protocol does not claim

- No novelty certificate for any `open` result.
- No claim about individual contributors.
- No inference from a failed measurement to a property of the platform.
