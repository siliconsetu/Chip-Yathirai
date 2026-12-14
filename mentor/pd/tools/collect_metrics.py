#!/usr/bin/env python3
"""Collect key metrics from every LibreLane run under configs/runs/ into pilot_results.csv
and pilot_results.json. Standard library only. Usage (from cpu8_pd/configs):
    python3 ../../../../mentor/pd/tools/collect_metrics.py
"""
import csv, glob, json, os, sys

KEYS = [
    "design__instance__count", "design__instance__area", "design__core__area", "design__die__area",
    "timing__setup__ws", "timing__setup__tns", "timing__hold__ws",
    "clock__skew__worst_setup", "clock__skew__worst_hold",
    "route__wirelength", "route__drc_errors", "antenna__violating__nets",
    "magic__drc_error__count", "klayout__drc_error__count", "design__lvs_error__count",
    "power__total", "design__max_slew_violation__count", "design__max_cap_violation__count",
]

def last_state(run):
    steps = sorted(d for d in glob.glob(os.path.join(run, "[0-9]*-*")) if os.path.isdir(d))
    for d in reversed(steps):
        p = os.path.join(d, "state_out.json")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                return os.path.basename(d), json.load(f).get("metrics", {})
    return None, {}

def main(root="runs"):
    rows, full = [], {}
    for run in sorted(glob.glob(os.path.join(root, "*"))):
        if not os.path.isdir(run): continue
        step, m = last_state(run)
        tag = os.path.basename(run)
        full[tag] = {"last_step": step, "metrics": m}
        row = {"run": tag, "last_step": step}
        for k in KEYS: row[k] = m.get(k, "")
        for k, v in m.items():  # anything overflow-related, whatever its exact name
            if "overflow" in k and k not in row: row[k] = v
        rows.append(row)
    if not rows:
        sys.exit(f"No runs found under {os.path.abspath(root)}")
    cols = []
    for r in rows:
        for k in r:
            if k not in cols: cols.append(k)
    with open("pilot_results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    with open("pilot_results.json", "w", encoding="utf-8") as f:
        json.dump(full, f, indent=1)
    print(f"{len(rows)} runs -> pilot_results.csv, pilot_results.json")
    for r in rows:
        print(f"{r['run']:<16} {str(r['last_step']):<34} setupWS={r['timing__setup__ws']} holdWS={r['timing__hold__ws']} "
              f"cells={r['design__instance__count']} routeDRC={r['route__drc_errors']} LVS={r['design__lvs_error__count']}")

if __name__ == "__main__":
    main(*sys.argv[1:])
