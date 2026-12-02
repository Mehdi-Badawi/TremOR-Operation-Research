#!/usr/bin/env python3
"""Standalone verifier for TremOR Operation Research Paper 4 (public release).

Stdlib only. Checks the public manuscript against the recorded verification
results, re-derives the arithmetic that can be recomputed from the reported
tables, and runs under two integer digit caps (4300 and 640).

Usage:
    python3 -B paper4_verify.py [--input-dir DIR] [--caps 4300,640] [--json-out FILE]

The input directory defaults to the directory that holds this script.
"""
import argparse
import hashlib
import json
import math
import os
import re
import sys
from fractions import Fraction

PAPER = 4
MANUSCRIPT = "PAPER%d_MANUSCRIPT.md" % PAPER
RESULTS = "PAPER%d_VERIFICATION_RESULTS.json" % PAPER
VERDICT = "insufficient evidence"
DEFAULT_CAPS = "4300,640"


class Failure(Exception):
    """Raised when a verification check fails."""


def require(ok, message):
    if not ok:
        raise Failure(message)


def read_ascii(path):
    with open(path, "rb") as handle:
        data = handle.read()
    require(all(b < 128 for b in data), "non-ASCII bytes in " + os.path.basename(path))
    require(b"\r" not in data, "CR byte in " + os.path.basename(path))
    return data.decode("ascii")


def parse_tables(text):
    tables, cur = [], []
    for line in text.split("\n"):
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                continue
            cur.append(cells)
        elif cur:
            tables.append(cur)
            cur = []
    if cur:
        tables.append(cur)
    return tables


def num(cell):
    return float(cell.replace("%", "").replace(",", "").strip())


def mean(values):
    return sum(values) / len(values)


def common_checks(text, res):
    require(res.get("paper") == PAPER, "paper number")
    require(res.get("operational_verdict") == VERDICT, "operational verdict in results")
    require("Standing Rule (7)" in text, "Standing Rule (7) text")
    require('"operational_verdict": "insufficient evidence"' in text, "verdict block in manuscript")
    pin = hashlib.sha256(text.encode("ascii")).hexdigest()
    require(pin == res.get("manuscript_sha256"), "manuscript digest pin")
    recorded = [t["rows"] for t in res["tables"]]
    require(parse_tables(text) == recorded, "manuscript tables differ from recorded tables")
    counts = res["headline_counts"]
    for name, value in sorted(res["headline_metrics"].items()):
        require(value in text, "headline value not in manuscript: " + name)
        require(text.count(value) == counts[name], "headline occurrence count changed: " + name)
    for digest in res["source_sha256"].values():
        require(re.fullmatch(r"[0-9a-f]{64}", digest) is not None, "source digest format")
    runs = res["original_replay"]["runs"]
    require(all(r["result"] == "PASS" for r in runs), "recorded original replay")


def upper_tail(n, k, p):
    return sum(math.comb(n, j) * p ** j * (1.0 - p) ** (n - j) for j in range(k, n + 1))


def lower_tail(n, k, p):
    return sum(math.comb(n, j) * p ** j * (1.0 - p) ** (n - j) for j in range(0, k + 1))


def bisect(func, increasing):
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if (func(mid) < 0.0) == increasing:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def clopper_pearson(k, n, alpha=0.05):
    lower = 0.0 if k == 0 else bisect(lambda p: upper_tail(n, k, p) - alpha / 2.0, True)
    upper = 1.0 if k == n else bisect(lambda p: lower_tail(n, k, p) - alpha / 2.0, False)
    return lower, upper


def paper_checks(text, res):
    cl = res["headline_metrics"]
    for name, value in sorted(cl.items()):
        require(value in text, "claim value missing: " + name)
    lo, hi = clopper_pearson(47, 52)
    require(
        "%.5f" % lo == cl["lower"] and "%.5f" % hi == cl["upper"],
        "exact interval for 47 of 52",
    )
    floor = clopper_pearson(16, 16)[0]
    first = clopper_pearson(17, 17)[0]
    require("%.4f" % floor == cl["floor_lower"], "n=16 maximum lower endpoint")
    require("%.4f" % first == cl["first_lower"], "n=17 maximum lower endpoint")
    require(floor < 0.8 <= first, "clearance threshold between n=16 and n=17")
    require("%.3f" % (0.05 ** (1.0 / 16.0)) == cl["one_sided"], "one-sided endpoint")
    require(
        Fraction(4, 5) ** 16 > Fraction(1, 40) and Fraction(4, 5) ** 17 <= Fraction(1, 40),
        "exact ratio comparison",
    )
    require(lo < 0.8, "overall lower endpoint below target")
    require(
        float(cl["union_out_recall"])
        >= max(float(cl["m_seven_out_recall"]), float(cl["ridge_out_recall"])) - 1e-9,
        "union recall",
    )
    require(
        float(cl["union_out_alert"])
        >= max(float(cl["m_seven_out_alert"]), float(cl["ridge_out_alert"])) - 1e-9,
        "union alert",
    )
    require(
        float(cl["intersection_out_alert"])
        <= min(float(cl["m_seven_out_alert"]), float(cl["ridge_out_alert"])),
        "intersection alert",
    )
    require(
        float(cl["m_seven_out_worst"]) > float(cl["m_four_out_worst"]),
        "M7c retains higher LOCZO worst cell",
    )
    drop4 = float(cl["m_four_in_coverage"]) - float(cl["m_four_out_coverage"])
    drop7 = float(cl["m_seven_in_coverage"]) - float(cl["m_seven_out_coverage"])
    require(drop7 < drop4, "M7c pooled drop smaller than M4")
    for t in parse_tables(text)[:2]:
        require(len(t) >= 5, "table size")
    return {
        "cp_47_of_52": ["%.5f" % lo, "%.5f" % hi],
        "floor_n16": "%.4f" % floor,
        "first_n17": "%.4f" % first,
        "m4_pooled_drop": round(drop4, 2),
        "m7c_pooled_drop": round(drop7, 2),
    }


def run_checks(input_dir):
    text = read_ascii(os.path.join(input_dir, MANUSCRIPT))
    res = json.loads(read_ascii(os.path.join(input_dir, RESULTS)))
    common_checks(text, res)
    derived = paper_checks(text, res)
    return {"tables": len(res["tables"]), "headline_values": len(res["headline_metrics"]),
            "derived": derived}


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Verify TremOR Paper %d public release files." % PAPER
    )
    parser.add_argument(
        "--input-dir",
        default=os.path.dirname(os.path.abspath(__file__)),
        help="directory holding manuscript and results JSON (default: script directory)",
    )
    parser.add_argument(
        "--caps",
        default=DEFAULT_CAPS,
        help="comma-separated integer digit caps (also used as recursion limit)",
    )
    parser.add_argument("--json-out", default=None, help="optional path for the JSON report")
    args = parser.parse_args(argv)
    caps = [int(c) for c in args.caps.split(",") if c.strip()]
    runs, ok = [], True
    for cap in caps:
        sys.setrecursionlimit(max(cap, 640))
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(cap)
        try:
            info = run_checks(args.input_dir)
            result = "PASS"
        except (Failure, OSError, ValueError, KeyError, IndexError, TypeError) as exc:
            info = {"error": "%s: %s" % (type(exc).__name__, exc)}
            result = "FAIL"
            ok = False
        runs.append({"cap": cap, "result": result, "detail": info})
    report = {
        "paper": PAPER,
        "operational_verdict": VERDICT,
        "result": "PASS" if ok else "FAIL",
        "runs": runs,
    }
    out = json.dumps(report, indent=2, sort_keys=True) + "\n"
    sys.stdout.write(out)
    if args.json_out:
        with open(args.json_out, "w", encoding="ascii", newline="\n") as handle:
            handle.write(out)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
