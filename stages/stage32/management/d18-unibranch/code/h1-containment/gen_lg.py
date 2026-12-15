"""Standalone lg job generator for d18 h0=1 containment disposal.

Replicates script_v2.script(D, m) (32R-69d, v2 component ideals) + the
mklg.py transform (d16all): remove every contained known curve from the
residual Bp by saturation, then fast-genus tail on the remainder with a
plane-image irreducibility check. No numpy/scipy/flint dependency: the
curve/point constants are in curves_data.json (extracted 2026-12-13 from
gate-d16 disposal/work/stoll/baselocus.py; gate: regenerates d16all
lg_0.sing byte-identically, see DESIGN.md).

Input targets.tsv: one line per class:  key <TAB> m <TAB> D
  D = comma list label:mult over 1..140 (judge decomposition, j18_glpk form)
Output: jobs/lg_<key>.sing and jobs/lg_jobs.txt
usage: python3 gen_lg.py targets.tsv
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
_d = json.load(open(os.path.join(HERE, "curves_data.json")))
CURVES = _d["CURVES"]
POINTS = {int(k): v for k, v in _d["POINTS"].items()}
NOL = {int(k): v for k, v in _d["NOL"].items()}
TESTS_SRC = open(os.path.join(HERE, "fg12_1215b.sing")).read()
TESTS = TESTS_SRC[TESTS_SRC.index("int hit = 0;"):]

def script(D, m):
    """Verbatim port of script_v2.script(D, m, genus=False)."""
    s = 'LIB "primdec.lib"; LIB "elim.lib"; LIB "normal.lib";\nring R = 10009,(a1,a2,a3,b1,b2,b3,c),dp; number z = 792;\n'
    s += "ideal S = a1^2+a2^2-b3^2, a2^2+a3^2-b1^2, a1^2+a3^2-b2^2, a1^2+a2^2+a3^2-c^2;\n"
    s += 'proc satur(ideal I, ideal Q) { def T = sat(I, Q); ideal R2; if (typeof(T) == "list") { R2 = T[1]; } else { R2 = T; } return(std(R2)); }\n'
    s += 'ideal MX = maxideal(1);\n'
    pts = sorted(set(NOL.values()))
    need_np = any(int(k) <= 92 and c > 1 for k, c in D.items())
    if need_np:
        s += "ideal NP = intersect(" + ",".join(f"std(S + ideal({POINTS[p]}))" for p in pts) + "); NP = std(NP);\n"
    parts, curve_ids = [], []
    for k, c in sorted(D.items()):
        k = int(k)
        if k <= 92:
            s += f"ideal G{k} = satur(std(S + ideal({','.join(CURVES[k-1])})), MX);\n"
            if c == 1:
                parts.append(f"G{k}")
            else:
                s += f"ideal G{k}p = satur(satur(std(S + G{k}^{c}), NP), MX);\n"
                parts.append(f"G{k}p")
            curve_ids.append(k)
        else:
            s += f"ideal N{k} = satur(std(S + ideal({POINTS[NOL[k]]})^{c}), MX);\n"
            parts.append(f"N{k}")
    s += "ideal Iall = " + (parts[0] if len(parts) == 1 else "intersect(" + ",".join(parts) + ")") + "; Iall = std(Iall);\n"
    s += f"int mm = {m}; int q; int r; int t;\n"
    s += "ideal Lsys; t = 0;\n"
    s += "for (q = 1; q <= ncols(Iall); q++) { if (Iall[q] != 0) { if (deg(Iall[q]) <= mm) { if (deg(Iall[q]) == mm) { t++; Lsys[t] = Iall[q]; } else { ideal U = maxideal(mm - deg(Iall[q])); for (r = 1; r <= ncols(U); r++) { t++; Lsys[t] = U[r] * Iall[q]; } kill U; } } } }\n"
    s += "ideal SS = std(S); \"H0 (h0):\", size(kbase(SS, mm)) - size(kbase(Iall, mm));\n"
    s += "ideal B = std(S + Lsys);\n\"base locus: dim\", dim(B), \" degree\", mult(B);\n"
    rem = " , ".join(f"G{i}" for i in curve_ids)
    s += f"ideal Dc = {('intersect(' + rem + ')') if len(curve_ids) > 1 else (rem if rem else 'ideal(1)')}; Dc = std(Dc);\n"
    s += 'def LL = sat(B, Dc); ideal Bp; if (typeof(LL) == "list") { Bp = std(LL[1]); } else { Bp = std(LL); } kill LL;\n'
    s += "\"base locus outside D's curves: dim\", dim(Bp), \" degree\", mult(Bp);\n"
    s += 'if (dim(Bp) != 2) { "residual not a curve"; quit; }\n'
    s += '"residual: dim", dim(Bp), " hilbPoly", hilbPoly(Bp);\n'
    return s + TESTS

# mklg.py transform (verbatim)
_T = open(os.path.join(HERE, "tail_fast_v2.sing")).read()
_k = _T.index("if (size(Fq) != 1"); _k = _T.index("\n", _k) + 1
FACT = 'list FFR = factorize(Fp[1]); if (size(FFR[1]) - 1 >= 2 || FFR[2][size(FFR[1])] >= 2) { "LG-REMAINDER-REDUCIBLE plane factors", size(FFR[1]) - 1; quit; } "LG-REMAINDER-INTEGRAL";\n'
TAIL = _T[:_k] + FACT + _T[_k:]
PRE = '''ideal RR = Bp; int kq; int nk = 0;
for (kq = 1; kq <= 92; kq++) { int nk0 = nk; execute("if (size(reduce(RR, Q" + string(kq) + ")) == 0) { def TT = sat(RR, Q" + string(kq) + "); if (typeof(TT) == \\"list\\") { RR = std(TT[1]); } else { RR = std(TT); } kill TT; nk++; }"); if (nk > nk0) { "  removed known curve", kq; } kill nk0; }
"remainder after known curves: dim", dim(RR), " degree", mult(RR), " known removed", nk;
if (dim(RR) < 2) { "LG-ONLY-KNOWN"; quit; }
Bp = RR; kill RR;
'''
END = " }\nquit;\n"

def lg_job(D, m):
    s = script(D, m)
    assert s.endswith(END), "script tail mismatch"
    kk = s.index("if (hit == 0) {")
    return s[:kk] + PRE + TAIL + "\nquit;\n"

if __name__ == "__main__":
    rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[1]) if l.strip()]
    os.makedirs("jobs", exist_ok=True)
    names = []
    for key, m, dstr in rows:
        D = {int(a): int(b) for a, b in (q.split(":") for q in dstr.split(","))}
        name = f"lg_{key}"
        with open(f"jobs/{name}.sing", "w", newline="\n") as f:
            f.write(lg_job(D, int(m)))
        names.append(name)
    with open("jobs/lg_jobs.txt", "w", newline="\n") as f:
        f.write("\n".join(names) + "\n")
    print("lg jobs", len(names))
