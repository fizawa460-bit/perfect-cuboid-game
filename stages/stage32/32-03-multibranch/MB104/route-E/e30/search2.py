import itertools, random, sys
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_dictionary.py')).read().split("if __name__ == '__main__':")[0])
import io, contextlib
octa = [v, -v, 1/v, -1/v, I*v, -I*v, I/v, -I/v,
        (v+1)/(v-1), (v-1)/(v+1), (1+v)/(1-v), (1-v)/(1+v),
        (v+I)/(v-I), (v-I)/(v+I), I*(v+1)/(v-1), I*(v-1)/(v+1),
        (v+1)/(I*(v-1)), (I*v+1)/(v+I), (v+I)/(I*v+1), (I*v-1)/(v-I)]
lib = [v**2, ((v+1)/(v-1))**2, (v**2+I)/(I*v**2+1), (v**2-1)/(v**2+1), v*(v+2)/(2*v+1),
       v**2*(v-2)/(2*v-1), (v**2+2*I*v)/(1+2*I*v), v**3, v*(v**2+3)/(3*v**2+1)]
srcs = [v, -v, 1/v, I*v, (v+1)/(v-1), (v+I)/(v-I), (2*v+1)/(v+2), (v+2)/(2*v+1)]
random.seed(1)
combos = list(itertools.product(range(len(lib)), range(len(octa)), range(len(srcs))))
random.shuffle(combos)
found = {}
NH2 = 0
for ka, km, ks in combos[:int(sys.argv[1]) if len(sys.argv)>1 else 700]:
    p1 = lib[ka]; p2 = octa[km].subs(v, lib[ka].subs(v, srcs[ks]))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        r = analyse(p1, p2, f"lib{ka} M{km} src{ks}")
    out = buf.getvalue()
    if r is None: continue
    import re
    d = int(re.search(r'expect 8\*delta = (\d+)', out).group(1))//8
    if d in (2,4) and ' h2,' in out:
        print(out, flush=True)
    if r is False:
        print("FAIL", out); 
print("done; h2 formula checks:", NH2)
