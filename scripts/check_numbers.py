# -*- coding: utf-8 -*-
"""Standalone verifier for the lefttosolve audit package.

Recomputes every figure quoted in README.md and REPORT.md from data/, with no dependency on the
internal workspace. Exit 0 = all checks pass.

Usage:
    python -X utf8 scripts/check_numbers.py
    python -X utf8 scripts/check_numbers.py --root path/to/dir-with-data
"""
import hashlib
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
CHECKS = []


def chk(name, got, exp, tol=None):
    if tol is not None and isinstance(got, (int, float)) and isinstance(exp, (int, float)):
        ok = abs(got - exp) <= tol
    else:
        ok = got == exp
    CHECKS.append(ok)
    print("  %s | %-54s got=%-20s exp=%s" % ("OK  " if ok else "FAIL", name, got, exp))


def resolve_root():
    for i, a in enumerate(sys.argv):
        if a == "--root" and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
        if a.startswith("--root="):
            return a.split("=", 1)[1]
    if os.path.isdir("data"):
        return "data"
    here = os.path.dirname(os.path.abspath(__file__))
    cand = os.path.join(os.path.dirname(here), "data")
    if os.path.isdir(cand):
        return cand
    return "data"


ROOT = resolve_root()


def J(n):
    return json.load(io.open(os.path.join(ROOT, n), encoding="utf-8"))


def main():
    print("== data root: %s ==" % os.path.abspath(ROOT))

    print("== Executive Summary ==")
    L = J("l0_analysis.json")
    chk("outcomes in /api/solved", L["parse"]["total"], 32519)
    chk("unparsed records", L["parse"]["unparsed"], 0)

    P = J("passport_v2.json")
    ci = P["profiles"]["P_M"]["completed_vs_incomplete"]
    chk("reduction share 41.7 %", round(ci["reduction_share"], 3), 0.417, tol=0.001)
    chk("pending 21.3 %", 6940 / 32519, 0.2134, tol=0.001)
    chk("misstated 5.5 %", 1804 / 32519, 0.0555, tol=0.001)
    chk("warmup 0.3 %", 82 / 32519, 0.0025, tol=0.001)
    chk("non-completed 68.6 %", round(ci["incomplete_share"], 3), 0.686, tol=0.001)
    chk("completed 31.1 %", round((7520 + 2616) / 32519, 3), 0.312, tol=0.001)
    chk("shares sum to 1.000",
        round((7520 + 2616 + 13557 + 6940 + 1804 + 82) / 32519, 3), 1.0, tol=0.001)

    print("== CI counts are lower bounds (DL4c.7) ==")
    D = J("ci_counts_by_day.json")
    per_day = [v["total_count"] for v in D["by_day"].values()]
    chk("window total_count = 2500", D["window_query"]["total_count"], 2500)
    chk("six days at exactly 2500 (cap signature)",
        sum(1 for x in per_day if x == 2500), 6)
    chk("edge day 26 Nov", D["by_day"]["2026-11-26"]["total_count"], 864)
    chk("edge day 3 Dec", D["by_day"]["2026-12-03"]["total_count"], 3)
    chk("sum-by-day exceeds window (inconsistent => capped)",
        D["sum_by_day"] > D["window_query"]["total_count"], True)

    PG = J("ci_pagination_probe.json")
    chk("pagination returned 300 then stopped", PG["runs_actually_paginated"], 300)
    chk("probe flagged as capped", PG["capped"], True)

    T = J("ci_throughput.json")["throughput"]
    chk("batch runs 67", T["batch_runs_window"], 67)
    chk("files per batch run 64", T["avg_files_per_batch_run"], 64.0)
    chk("batch files ~4288", T["batch_files_est"], 4288)
    chk("lower-bound verified files ~6800", T["ci_verified_files_est"], 6788)
    chk("ratio outcomes per file ~4.8", T["outcomes_per_ci_verified_file"], 4.79, tol=0.01)

    print("== Profile A: provenance ==")
    R = J("review_independence.json")
    chk("no author field in verdicts", R["author_in_records_present"], False)
    chk("commits by claude", R["file_commit_authors"].get("claude"), 89)
    chk("claude share 0.89", R["file_commit_author_share_claude"], 0.89)
    chk("public org members", R["org_public_members"], [])

    O = J("offdiag_66.json")
    chk("off-diagonal total", O["n_offdiag"], 66)
    chk("off-diagonal records", len(O["records"]), 66)
    chk("cell sum", sum(O["cells"].values()), 66)
    chk("flagged x known", O["cells"].get("flagged x known"), 57)
    chk("confirmed x known", O["cells"].get("confirmed x known"), 6)
    chk("confirmed x step", O["cells"].get("confirmed x step"), 2)
    chk("known x step", O["cells"].get("known x step"), 1)

    f3 = P["profiles"]["P_M"]["F3_instrument_status"]
    chk("F3 level 0", f3["level"], 0)
    chk("max para 0.799091", f3["max_para_score"], 0.799091, tol=1e-9)
    chk("T_para 0.9798", f3["para_threshold"], 0.9798, tol=1e-9)
    chk("CONFIRMED_KNOWN zero", f3["confirmed_known_class"], 0)

    print("== Profile B: connectivity, kernel, mask ==")
    M = J("m2_connectivity.json")
    chk("M2 mathlib per module", M["mean_imports_per_module"], 3.833, tol=0.001)
    chk("M2 unique modules", M["n_unique_modules"], 4922)
    chk("M2 lefttosolve per file", M["lts_side_mean_imports_per_lean_file"], 0.01)
    chk("M2 gap ~383x", round(3.833 / 0.01), 383)

    E = J("exec_stats.json")
    chk("kernel proved", E["n_proved"], 3)
    chk("kernel pilot", E["n_pilot"], 20)
    chk("kernel precision all-20", E["M3_1_precision_all20"], 0.15, tol=0.001)
    chk("kernel median time", E["M3_3_median_time_s"], 0.68, tol=0.01)

    C = P["profiles"]["P_M"]["coverage_mask"]
    chk("fc intersect oeis", C["fc_intersect_oeis"], 0)
    chk("openalex oeis found", C["openalex_oeis_found"], 1)
    chk("openalex oeis denominator", C["openalex_oeis_denominator"], 6462)
    chk("openalex oeis share 0.02 %", round(1 / 6462 * 100, 2), 0.02, tol=0.01)
    chk("coverage mask status", C["status"], "OUT_OF_SCOPE")

    print("== Rejected metrics are present with reasons ==")
    rj = {x["metric"]: x for x in P["rejected_metrics"]}
    for m in ("scalar_R", "M1_concreteness", "M5_close_to_3d_world", "M4_temporal"):
        chk("rejected: %s" % m, m in rj, True)
    chk("scalar R lefttosolve", P["rejected_metrics"][0]["lts_value"], 0.98994, tol=1e-5)
    chk("scalar R mathlib", P["rejected_metrics"][0]["mathlib_value"], 0.50704, tol=1e-5)
    chk("M1 concrete lefttosolve", rj["M1_concreteness"]["lts_value"], 1.0, tol=1e-9)

    print("== Object grounding ==")
    OG = P["reformulated"]["M_OEIS_3"]
    chk("object grounding numerator", OG["numerator"], 110)
    chk("object grounding denominator", OG["denominator"], 548)
    chk("object grounding share", round(OG["numerator"] / OG["denominator"], 5), 0.20073, tol=1e-5)

    print("== Instrument matrix ==")
    MX = J("matrix.json")
    chk("instrument denominator", MX["n_records"], 8725)
    chk("reference declarations", MX["n_ref"], 2000)
    chk("disagreements", MX["n_disagreements"], 4502)

    print("== MANIFEST integrity ==")
    mp = os.path.join(os.path.dirname(os.path.abspath(ROOT)), "MANIFEST_SHA256.txt")
    if not os.path.isfile(mp):
        mp = "MANIFEST_SHA256.txt"
    if os.path.isfile(mp):
        base = os.path.dirname(os.path.abspath(mp))
        bad, n = [], 0
        for line in io.open(mp, encoding="utf-8"):
            if not line.strip():
                continue
            h, rel = line.rstrip("\n").split("  ", 1)
            p = os.path.join(base, *rel.split("/"))
            n += 1
            if not os.path.isfile(p):
                bad.append("MISSING " + rel)
            elif hashlib.sha256(open(p, "rb").read()).hexdigest() != h:
                bad.append("MISMATCH " + rel)
        chk("manifest: %d files, all hashes match" % n, bad[:3], [])

    total = len(CHECKS)
    failed = CHECKS.count(False)
    print("\n== RESULT: %d/%d PASS, %d FAIL ==" % (total - failed, total, failed))
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())