#!/usr/bin/env python3
# Aggregate shard outputs for ell37k5 / ell41k5 and compare with RESULTS.md.
import os, sys
BASE = "/root/p13-repro-20261219"
EXPECTED = {
    37: {"tested": 37**7, "counts": {"5106":1,"5115":2,"5124":1,"5142":1,"5151":2,
                                      "5160":1,"5304":1,"5340":1,"5412":1,"5421":1}},
    41: {"tested": 41**7, "counts": {"5034":1,"5043":1,"5214":1,"5223":1,"5232":1,
                                      "5241":1,"5304":3,"5313":1,"5331":1,"5340":3,
                                      "5403":1,"5412":1,"5421":1,"5430":1,"5601":1,"5610":1}},
}
for ell in (37, 41):
    d = os.path.join(BASE, "results", f"ell{ell}k5")
    files = sorted(f for f in os.listdir(d) if f.endswith(".out")) if os.path.isdir(d) else []
    tested = 0
    counts = {}
    for fn in files:
        with open(os.path.join(d, fn)) as f:
            for line in f:
                line = line.strip()
                if line.startswith("tested="):
                    tested += int(line.split()[0].split("=")[1])
                elif ": " in line:
                    lab, n = line.split(": ")
                    counts[lab] = counts.get(lab, 0) + int(n)
    exp = EXPECTED[ell]
    print(f"ell={ell} shards={len(files)}/{ell*ell} tested={tested} expected={exp['tested']} "
          f"complete={tested==exp['tested']}")
    print(f"  counts={dict(sorted(counts.items()))}")
    print(f"  match_expected={counts==exp['counts']}")
    if counts != exp["counts"]:
        keys = sorted(set(counts) | set(exp["counts"]))
        for k in keys:
            if counts.get(k,0) != exp["counts"].get(k,0):
                print(f"  DIFF {k}: got {counts.get(k,0)} expected {exp['counts'].get(k,0)}")
