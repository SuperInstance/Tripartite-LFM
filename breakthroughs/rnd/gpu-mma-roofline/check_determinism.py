#!/usr/bin/env python3
"""check_determinism.py -- apply the PRE-REGISTERED decision rules for E3/E4.

Compares the GPU output (determinism_int.cu / determinism_float.cu) against
the independent CPU oracle (cpu_oracle.c) and prints the verdicts.

Usage:
  python3 check_determinism.py --e3 logs/E3.txt --e4 logs/E4.txt --oracle logs/oracle.txt
"""
import argparse
import sys


def parse(path):
    out = {}
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            out[k] = v
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--e3", required=True)
    ap.add_argument("--e4", required=True)
    ap.add_argument("--oracle", required=True)
    args = ap.parse_args()
    e3, e4, orc = parse(args.e3), parse(args.e4), parse(args.oracle)
    fails = []

    def check(name, ok, detail=""):
        print("  [%s] %s %s" % ("PASS" if ok else "FAIL", name, detail))
        if not ok:
            fails.append(name)

    print("=== E3 INTEGER DETERMINISM ISLAND ===")
    check("input digest matches CPU oracle",
          e3.get("INPUT_DIGEST_INT") == orc.get("ORACLE_INT_DIGEST"),
          "%s vs %s" % (e3.get("INPUT_DIGEST_INT"), orc.get("ORACLE_INT_DIGEST")))
    check("100 launches, zero bit divergence (reduction)",
          e3.get("E3_INT_DIVERGENT") == "0", "divergent=%s" % e3.get("E3_INT_DIVERGENT"))
    check("GPU reduction == CPU oracle byte for byte",
          e3.get("E3_INT_FIRST") == orc.get("ORACLE_INT_FIXED"),
          "%s vs %s" % (e3.get("E3_INT_FIRST"), orc.get("ORACLE_INT_FIXED")))
    check("MMA inputs match CPU oracle (A)",
          e3.get("MMA_A_DIGEST") == orc.get("ORACLE_MMA_INT_A_DIGEST"))
    check("MMA inputs match CPU oracle (B)",
          e3.get("MMA_B_DIGEST") == orc.get("ORACLE_MMA_INT_B_DIGEST"))
    check("INT8 MMA result == CPU integer maths, byte for byte",
          e3.get("MMA_C_DIGEST") == orc.get("ORACLE_MMA_INT_REF_DIGEST"),
          "%s vs %s" % (e3.get("MMA_C_DIGEST"), orc.get("ORACLE_MMA_INT_REF_DIGEST")))
    check("100 launches, zero bit divergence (INT8 MMA)",
          e3.get("E3_MMA_DIVERGENT") == "0", "divergent=%s" % e3.get("E3_MMA_DIVERGENT"))
    check("MMA self-check vs host maths", e3.get("E3_MMA_SELFCHECK") == "PASS",
          e3.get("E3_MMA_SELFCHECK"))

    print("=== E4 FLOAT NON-DETERMINISM CONTROL ===")
    check("input digest matches CPU oracle",
          e4.get("INPUT_DIGEST_FLOAT") == orc.get("ORACLE_FLOAT_DIGEST"))
    check("float reduction reproducible against CPU under the SAME order",
          e4.get("E4_FIXED_BITS") == orc.get("ORACLE_FLOAT_FIXED"),
          "%s vs %s" % (e4.get("E4_FIXED_BITS"), orc.get("ORACLE_FLOAT_FIXED")))
    check("chunked-order result reproduces the CPU oracle",
          e4.get("E4_CHUNK_BITS") == orc.get("ORACLE_FLOAT_CHUNKED"),
          "%s vs %s" % (e4.get("E4_CHUNK_BITS"), orc.get("ORACLE_FLOAT_CHUNKED")))
    d1 = e4.get("E4_D1_LAUNCH_DIVERGENT")
    d2 = e4.get("E4_D2_ORDER_BITS_DIFFER")
    d4 = e4.get("E4_D4_MMA_ORDER_BITS_DIFFER")
    err_fixed = float(e4.get("E4_D3_RELERR_FIXED", "0") or 0)
    err_chunk = float(e4.get("E4_D3_RELERR_CHUNKED", "0") or 0)
    err_mma = float(e4.get("E4_D4_MMA_MAX_ABS_ERR_VS_DOUBLE", "0") or 0)
    print("  D1 launch-to-launch divergent launches : %s" % d1)
    print("  D2 order sensitivity (bits differ)     : %s (ULP %s)"
          % (d2, e4.get("E4_D2_ORDER_ULP")))
    print("  D3 relative error vs double reference  : fixed %.6g, chunked %.6g"
          % (err_fixed, err_chunk))
    print("  D4 MMA order sensitivity (bits differ) : %s (ULP %s, abs err %.6g)"
          % (d4, e4.get("E4_D4_MMA_ORDER_ULP"), err_mma))
    order_sensitive = (d2 == "1") or (d4 == "1")
    lossy = (err_fixed > 0) or (err_chunk > 0) or (err_mma > 0)
    control_fires = order_sensitive and lossy
    print("  VERDICT E4: control %s (order sensitive=%s, lossy=%s)"
          % ("FIRES (island's justification demonstrated on this card)"
             if control_fires else
             "DOES NOT FIRE (honest negative: float path was order-insensitive here)",
             order_sensitive, lossy))

    print("=== SUMMARY ===")
    if fails:
        print("  E3 KILL FIRES: %s" % ", ".join(fails))
        sys.exit(1)
    print("  E3 KILL DOES NOT FIRE: the integer path was bit-identical across 100 launches "
          "and byte-identical to the CPU oracle.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
