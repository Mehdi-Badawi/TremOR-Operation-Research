#!/usr/bin/env python3
"""Standalone verifier for TremOR Operation Research Paper 1 (public release).

Stdlib only. Checks the public manuscript against the recorded verification
results, re-derives the arithmetic that can be recomputed from the reported
tables, and runs under two integer digit caps (4300 and 640).

Usage:
    python3 -B paper1_verify.py [--input-dir DIR] [--caps 4300,640] [--json-out FILE]

The input directory defaults to the directory that holds this script.
"""
import argparse
import hashlib
import json
import math
import os
import re
import sys

PAPER = 1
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
    cross, paired, verdicts = parse_tables(text)[:3]
    hm = res["headline_metrics"]
    rows = paired[1:]
    require(len(rows) == 10, "ten paired splits")
    changes = [num(r[3]) for r in rows]
    require(
        abs(mean(changes) - num(hm["mean_paired_size_change"])) < 5e-5,
        "mean paired size change",
    )
    require(sum(1 for c in changes if c < 0) == 4, "smaller-set split count")
    m4 = [num(r[1]) for r in rows]
    m6b = [num(r[2]) for r in rows]
    require(abs(mean(m4) - num(hm["m4_worst"])) < 1e-4, "M4 mean worst-cell coverage")
    require(abs(mean(m6b) - num(hm["m6b_worst"])) < 1e-4, "M6b mean worst-cell coverage")
    require(sum(1 for v in m6b if v >= 0.8) == 4, "splits with worst cell at least 0.80")
    wins = [int(r[0]) for r in rows if num(r[3]) < 0 and num(r[2]) >= 0.8 and int(r[4]) >= 13]
    require(wins == [9], "conjunction seeds")
    body = {r[0]: r for r in cross[1:]}
    require(max(body, key=lambda m: num(body[m][2])) == "M4", "highest worst-cell method")
    require(num(body["M2"][2]) < num(body["M4"][2]), "M2 below M4")
    for m, r in body.items():
        require(num(r[5]) + 0.005 >= abs(num(r[4])), "absolute gap bound for " + m)
    for r in verdicts[1:]:
        require(sum(int(x) for x in r[1:]) == 10, "verdict row total for " + r[0])
    return {"mean_paired_change": round(mean(changes), 4), "mean_m4_worst": round(mean(m4), 5),
            "mean_m6b_worst": round(mean(m6b), 5), "conjunction_seeds": wins}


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
