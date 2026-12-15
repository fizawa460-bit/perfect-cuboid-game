"""Tally lg jobs with the four disjoint counts.

Verdict classes (closed):
  integral   LG-REMAINDER-INTEGRAL + FASTGENUS bound >= 2  (Lemma G)
  only-known LG-ONLY-KNOWN                                 (Lemma K)
Needs stage 2 (verdict determined, not yet closed):
  reducible  LG-REMAINDER-REDUCIBLE   -> rr jobs (mkrr.py)
  low        integral but bound <= 1  -> individual (cgq/cgp/pic0 type)
  not-a-curve / gave-up               -> individual
Cap-no-verdict: CAP-HIT line present. Unstarted: no .out.

usage: python3 tally.py [jobs_dir]   (default: jobs)
Writes tally.json + stage2 lists (reducible.txt, low.txt, cap.txt).
"""
import glob, json, os, re, sys, collections

d = sys.argv[1] if len(sys.argv) > 1 else "jobs"
names = [l.strip() for l in open(os.path.join(d, "lg_jobs.txt")) if l.strip()]
c = collections.Counter()
lists = collections.defaultdict(list)
bounds = collections.Counter()
for n in names:
    p = os.path.join(d, n + ".out")
    if not os.path.exists(p):
        c["unstarted"] += 1; lists["unstarted"].append(n); continue
    s = open(p, errors="replace").read()
    if "CAP-HIT" in s:
        c["cap-no-verdict"] += 1; lists["cap"].append(n); continue
    m = re.findall(r"FASTGENUS(?: lower bound)? (-?\d+)", s)
    if "LG-ONLY-KNOWN" in s:
        c["verdict/only-known"] += 1
    elif "LG-REMAINDER-INTEGRAL" in s and m:
        b = int(m[-1]); bounds[b] += 1
        if b >= 2:
            c["verdict/integral"] += 1
        else:
            c["verdict/low"] += 1; lists["low"].append(n)
    elif "LG-REMAINDER-REDUCIBLE" in s:
        c["verdict/reducible"] += 1; lists["reducible"].append(n)
    elif "residual not a curve" in s:
        c["verdict/not-a-curve"] += 1; lists["low"].append(n)
    elif "FAST:" in s:
        c["verdict/gave-up"] += 1; lists["low"].append(n)
    else:
        c["cap-no-verdict"] += 1; lists["cap"].append(n)

total = len(names)
verdict = sum(v for k, v in c.items() if k.startswith("verdict/"))
closed = c["verdict/integral"] + c["verdict/only-known"]
print(f"total {total}")
print(f"  verdict determined : {verdict}  (closed {closed} = integral {c['verdict/integral']} + only-known {c['verdict/only-known']})")
print(f"  stage2 needed      : reducible {c['verdict/reducible']}, low/other {c['verdict/low']+c['verdict/not-a-curve']+c['verdict/gave-up']}")
print(f"  cap-no-verdict     : {c['cap-no-verdict']}")
print(f"  unstarted          : {c['unstarted']}")
print(f"  remainder bounds   : {dict(sorted(bounds.items()))}")
json.dump({"total": total, "counts": dict(c), "bounds": {str(k): v for k, v in sorted(bounds.items())}},
          open("tally.json", "w"), indent=1)
for k in ("reducible", "low", "cap", "unstarted"):
    with open(f"{k}.txt", "w") as f:
        f.write("\n".join(lists[k]) + ("\n" if lists[k] else ""))
