#!/usr/bin/env python3
"""analyze.py -- apply the PRE-REGISTERED decision rules for E1 and E2.

Reads the CSV emitted by roofline_int.cu / roofline_float.cu and prints the
verdicts. The thresholds below are the ones written into RUNBOOK.md BEFORE
any measurement; they are not adjusted after the fact.

Usage:
  python3 analyze.py --e1 logs/E1.csv --e2 logs/E2.csv [--clock-mhz 2100]
"""
import argparse
import csv
import sys

# ---- pre-registered thresholds (frozen in RUNBOOK.md) ----
PLATEAU_FRACTION_OF_PEAK = 0.60   # E1: sweep plateau vs register-resident MMA peak
FLOAT_FRACTION_OF_INT = 0.80      # E2: float plateau vs integer plateau
KNEE_TOLERANCE = 0.25             # E2: relative difference between the two knees
MEM_AXIS_CALIBRATION = 0.80       # validity: memory-bound points vs triad bandwidth
CLOCK_AGREEMENT = 0.10            # validity: wall time vs clock64-derived time


def read_rows(path):
    """Parse the CSV emitted by the roofline programs (comment lines and the
    header line are skipped)."""
    header = None
    rows = []
    with open(path, newline="") as fh:
        for row in csv.reader(fh):
            if not row or not row[0].strip():
                continue
            if row[0].lstrip().startswith("#"):
                continue
            if header is None:
                header = [h.strip() for h in row]
                continue
            rec = {}
            for i, key in enumerate(header):
                rec[key] = row[i] if i < len(row) else ""
            rows.append(rec)
    if header is None:
        raise SystemExit("no CSV header found in %s" % path)
    return rows


def pick(rows, config):
    for r in rows:
        if r["config"] == config:
            return r
    return None


def mix_points(rows):
    pts = []
    for r in rows:
        if r["config"].startswith("mix_R"):
            pts.append((float(r["intensity_ops_per_byte"]), float(r["achieved_TOPS"]),
                        float(r["achieved_GBps"])))
    pts.sort()
    return pts


def fit_slope(points):
    """Least squares slope of TOPS vs intensity, forced through the origin."""
    num = sum(i * t for i, t, _ in points)
    den = sum(i * i for i, _, _ in points)
    return num / den if den else 0.0


def analyse(tag, rows, peak_config, plateau_min_frac, other_plateau=None):
    print("=== %s ===" % tag)
    triad = pick(rows, "triad_f32")
    peak = pick(rows, peak_config)
    pts = mix_points(rows)
    if triad is None or peak is None or not pts:
        print("INCOMPLETE: missing triad/peak/sweep rows -- no verdict.")
        return None
    b_mem = float(triad["achieved_GBps"])
    c_peak = float(peak["achieved_TOPS"])
    max_i = pts[-1][0]
    plateau = max(t for _, t, _ in pts)
    # knee: the intensity where the memory-bound line meets the plateau
    mem_pts = [p for p in pts if p[2] >= MEM_AXIS_CALIBRATION * b_mem]
    slope = fit_slope(mem_pts) if len(mem_pts) >= 2 else 0.0
    knee = (plateau / slope) if slope > 0 else float("inf")
    # the intensity at which the measured curve first reaches 90% of plateau
    i90 = None
    for i, t, _ in pts:
        if t >= 0.90 * plateau:
            i90 = i
            break
    print("  memory roof (triad)      : %.2f GB/s" % b_mem)
    print("  compute roof (%s): %.3f TOPS" % (peak_config, c_peak))
    print("  sweep plateau            : %.3f TOPS" % plateau)
    print("  plateau / compute roof    : %.3f (pre-registered bar %.2f)"
          % (plateau / c_peak if c_peak else 0.0, plateau_min_frac))
    print("  fitted memory-bound slope : %.6g TOPS per op/byte" % slope)
    print("  KNEE (fit)                : %.4g ops/byte" % knee)
    print("  measured 90%%-of-plateau at: %s ops/byte" % ("%.4g" % i90 if i90 else "never"))
    print("  swept intensity range     : %.4g .. %.4g ops/byte" % (pts[0][0], max_i))

    # validity (instrument) checks
    if len(mem_pts) < 2:
        print("  VALIDITY: too few memory-bound sweep points to fit the memory roof")
    if not mem_pts or max(g for _, _, g in pts) < MEM_AXIS_CALIBRATION * b_mem:
        print("  VALIDITY: WARN no sweep point reached %.0f%% of triad bandwidth"
              % (100 * MEM_AXIS_CALIBRATION))
    if i90 is None:
        print("  VALIDITY: WARN the sweep never reached 90%% of its own plateau")

    roof_hit = (c_peak > 0) and (plateau >= plateau_min_frac * c_peak)
    knee_in_range = (knee != float("inf")) and (knee <= max_i)
    kill_fired = (not roof_hit) or (not knee_in_range)
    print("  VERDICT %s: compute-roofed=%s (roof hit=%s, knee inside swept range=%s) -> %s"
          % (tag, "YES" if (roof_hit and knee_in_range) else "NO", roof_hit, knee_in_range,
             "KILL FIRES (claim falsified)" if kill_fired else "KILL DOES NOT FIRE"))
    return {"b_mem": b_mem, "c_peak": c_peak, "plateau": plateau, "knee": knee,
            "roof_hit": roof_hit, "knee_in_range": knee_in_range, "kill_fired": kill_fired}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--e1", required=True)
    ap.add_argument("--e2", required=True)
    ap.add_argument("--clock-mhz", type=float, default=None)
    args = ap.parse_args()
    e1 = read_rows(args.e1)
    e2 = read_rows(args.e2)
    r1 = analyse("E1 INTEGER-ACCUM ROOFLINE", e1, "mma_peak_int", PLATEAU_FRACTION_OF_PEAK)
    r2 = analyse("E2 FLOAT-ACCUM ROOFLINE", e2, "mma_peak_f16", FLOAT_FRACTION_OF_INT)
    if r1 and r2:
        ki, kf = r1["knee"], r2["knee"]
        print("=== E2 vs E1 ===")
        print("  int plateau %.3f TOPS, float plateau %.3f TOPS, ratio %.3f (pre-registered bar %.2f)"
              % (r1["plateau"], r2["plateau"],
                 r2["plateau"] / r1["plateau"] if r1["plateau"] else 0.0, FLOAT_FRACTION_OF_INT))
        if ki and kf and ki != float("inf") and kf != float("inf"):
            rel = abs(kf - ki) / ki
            print("  knee int %.4g, knee float %.4g, relative difference %.3f (bar %.2f)"
                  % (ki, kf, rel, KNEE_TOLERANCE))
            same = rel <= KNEE_TOLERANCE
        else:
            print("  knee comparison undefined")
            same = False
        ratio_ok = (r1["plateau"] > 0) and (r2["plateau"] >= FLOAT_FRACTION_OF_INT * r1["plateau"])
        print("  VERDICT E2: float saturates like integer = %s (plateau bar=%s, knee bar=%s) -> %s"
              % ("YES" if (ratio_ok and same) else "NO", ratio_ok, same,
                 "KILL FIRES (claim falsified)" if not (ratio_ok and same)
                 else "KILL DOES NOT FIRE"))
    else:
        print("INCOMPLETE: E1 or E2 missing rows -- no E2-vs-E1 verdict.")
        sys.exit(3)


if __name__ == "__main__":
    main()
