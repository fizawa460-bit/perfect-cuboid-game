"""Stage 2: Lemma G by components for reducible-remainder lg jobs.

Port of d16all/mkrr.py: lg script up to 'Bp = RR;' (known curves removed),
then minAssGTZ + normal.lib genus of each component (cg tail).
Reads reducible.txt (from tally.py), writes jobs/rr_<key>.sing + jobs/rr_jobs.txt.
usage: python3 mkrr.py
"""
import os

CG = '''list MA = minAssGTZ(Bp); int ia; int GS = 0; int GL;
for (ia = 1; ia <= size(MA); ia++) { ideal QA = std(MA[ia]); if (dim(QA) == 2) { intvec HQ = hilbPoly(QA); int paq = 1 - HQ[1];
  if (mult(QA) <= 2 || paq <= 0) { GL = 0; } else { GL = genus(QA); }
  "COMP degree", mult(QA), " pa", paq, " genus", GL; if (GL > 0) { GS = GS + GL; } kill HQ; kill paq; } kill QA; }
"GENUS-SUM", GS;
quit;
'''
jobs = [l.strip() for l in open("reducible.txt") if l.strip()]
names = []
for j in jobs:
    s = open(f"jobs/{j}.sing").read()
    k = s.index("Bp = RR; kill RR;"); k = s.index("\n", k) + 1
    name = "rr_" + j[3:]
    with open(f"jobs/{name}.sing", "w", newline="\n") as f:
        f.write(s[:k] + 'LIB "primdec.lib"; LIB "normal.lib";\n' + CG)
    names.append(name)
with open("jobs/rr_jobs.txt", "w", newline="\n") as f:
    f.write("\n".join(names) + ("\n" if names else ""))
print("rr jobs", len(names))
