#!/usr/bin/env python3
"""Extract a proxy-provider pool (proxies only) from build_clash.py output.

Drops public-vpn (university relay) nodes and hosting-flagged spares so the
pool stays residential-only. Fails without touching the output file when
fewer than MIN_NODES remain, so a bad refresh never replaces a good pool.
"""
import re
import sys

MIN_NODES = 4
MAX_NODES = 12


def main(src, dst):
    text = open(src, encoding="utf-8").read()
    m = re.search(r"^proxies:\n(.*?)\n\nproxy-groups:", text, re.S | re.M)
    if not m:
        print("ERROR: no proxies section in %s" % src, file=sys.stderr)
        return 1
    blocks = re.split(r"(?m)(?=^  - name:)", m.group(1).strip("\n"))
    kept = []
    for b in blocks:
        if not b.strip():
            continue
        name_line = b.splitlines()[0]
        if "pubvpn" in name_line or "备胎" in name_line:
            continue
        if "proto: tcp" not in b:
            continue
        kept.append(b.rstrip("\n"))
    kept = kept[:MAX_NODES]
    if len(kept) < MIN_NODES:
        print("ERROR: only %d residential TCP nodes, keeping old pool" % len(kept),
              file=sys.stderr)
        return 1
    with open(dst, "w", encoding="utf-8") as f:
        f.write("# JP residential pool from VPN Gate public list; auto-refreshed.\n")
        f.write("proxies:\n" + "\n".join(kept) + "\n")
    print("pool nodes: %d -> %s" % (len(kept), dst))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
