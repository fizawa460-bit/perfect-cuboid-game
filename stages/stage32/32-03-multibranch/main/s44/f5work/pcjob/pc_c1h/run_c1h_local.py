# 自宅PC用: 主張1（壁の外の点で Δ>=0）を、まとめた組（groups_comb.pkl の 2000: 悪い構造73個＋良い構造67個）で厳密に検証する。
# 偶奇32通り × 壁の間の区画6つ = 192区画。区画ごとに
#   1) 線形の検証器 prove5 で区画全体を調べる（速い）。証明書が出ない葉（BAD leaf）は記録して続ける。
#   2) BAD 葉が少なければ、その葉の領域だけを2次式の正確な検証器で証明し直す（../c1h/hybrid1.py）。
#   3) 線形が止まらない区画（BAD 葉が MAXBAD を超える・時間切れ・その他の失敗）は、区画全体を正確な検証器で調べる（../c1x/run1x.py、5分ごとに保存点）。
# 使い方:  gcc -O2 -o prove5 prove5.c   （WSL か MSYS2 の gcc）
#          python3 run_c1h_pc.py 並列数        例: python3 run_c1h_pc.py 12
# 出力: out_c1h/summary.txt（1行1区画: 区画名 PASS/FAIL 方法 詳細）。止めても、もう一度同じコマンドで続きから（PASS の区画は飛ばす）。
import sys, os, subprocess, glob, pickle
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
P = int(sys.argv[1]) if len(sys.argv) > 1 else 12
LT = int(os.environ.get('LINEAR_TIMEOUT', '3600')); MAXBAD = os.environ.get('MAXBAD', '300')
c1x = os.path.join(here, '..', 'c1x'); c1h = os.path.join(here, '..', 'c1h')
out = 'out_c1h'; lin = f'{out}/lin'; inst = f'{out}/inst'; cells = f'{out}/cells'
for d in (out, lin, inst, cells): os.makedirs(d, exist_ok=True)
summ = f'{out}/summary.txt'
prove = os.path.join(here, 'prove5.exe' if os.name == 'nt' else 'prove5')
if not os.path.exists(prove):
    subprocess.run(['gcc', '-O2', '-o', prove, 'prove5.c', '-lm'], check=True)
# 1. linear instances (32 parity classes), JS=40 slices
if len(glob.glob(f'{lin}/c_g2000_*.txt')) < 32:
    print('making linear instances ...', flush=True)
    os.environ['GRP'] = 'groups_comb.pkl'; os.environ.setdefault('JS', '40'); os.environ.setdefault('MERGE', '1')
    src = open('mkgrp2.py').read().replace("fn=f'/tmp/c_{name}_", f"fn=f'{lin}/c_{{name}}_")
    g = {'__name__': 'mk'}; exec(src, g)
    for f in g['write']('g2000', g['G2'][2000]):
        subprocess.run([sys.executable, 'export.py', f, f[:-4] + '.txt'], capture_output=True, check=True); os.remove(f)
# 2. exact instances (192 cells)
if len(glob.glob(f'{inst}/c1_*.pkl')) < 192:
    print('making exact instances ...', flush=True)
    subprocess.run([sys.executable, os.path.join(c1x, 'mkC1b.py'), os.path.join(here, 'groups_comb.pkl'), '2000', inst], check=True, capture_output=True)
done = set()
if os.path.exists(summ):
    for l in open(summ):
        p = l.split()
        if len(p) > 1 and p[1] in ('PASS','FAIL'): done.add(p[0])
def log(line):
    with open(summ, 'a') as fo: fo.write(line + '\n')
    print(line, flush=True)
def exact(name, why):
    r = subprocess.run([sys.executable, os.path.join(c1x, 'run1x.py'), os.path.abspath(f'{inst}/{name}.pkl')], capture_output=True, text=True)
    res = (r.stdout.strip().split('\n') or [''])[-1]
    ok = r.returncode == 0 and ' fail 0 left 0' in res
    log(f"{name} {'PASS' if ok else 'FAIL'} exact({why}) {res if r.returncode == 0 else 'ERROR ' + r.stderr.strip()[-200:]}")
def cell(name):
    if os.path.exists(f'{inst}/{name}.ckpt'): return exact(name, 'resume')
    r5 = name.split('_')[1]
    ctxt = f'{cells}/{name}.txt'; cerr = f'{cells}/{name}.err'
    subprocess.run([sys.executable, os.path.join(c1h, 'mkcell.py'), f'{lin}/c_g2000_{r5}.txt', f'{inst}/{name}.pkl', ctxt], check=True)
    env = dict(os.environ, UNDD='60', FRACD='40', MAXBAD=MAXBAD)
    try:
        with open(cerr, 'w') as fe:
            r = subprocess.run([prove, ctxt, '0'], stdout=subprocess.PIPE, stderr=fe, text=True, timeout=(3600 if name.endswith('_01010111') else LT), env=env)
        res = (r.stdout.strip().split('\n') or [''])[-1]
    except subprocess.TimeoutExpired:
        os.remove(ctxt); return exact(name, 'linear timeout')
    os.remove(ctxt)
    if ' bad 0 ' in res + ' ':
        os.remove(cerr); return log(f'{name} PASS linear {res}')
    errtxt = open(cerr).read()
    nbad = errtxt.count('BAD leaf')
    try: bad = int(res.split('bad')[1].split()[0])
    except Exception: bad = -1
    if 'MAXBAD' in res or 'too deep' in errtxt or 'not on wall' in errtxt or nbad != bad:
        return exact(name, f'linear bad {bad}')
    h = subprocess.run([sys.executable, os.path.join(c1h, 'hybrid1.py'), cerr, f'{inst}/{name}.pkl'], capture_output=True, text=True)
    hres = (h.stdout.strip().split('\n') or [''])[-1]
    if h.returncode == 0 and ' fail 0 left 0' in hres:
        os.remove(cerr); return log(f'{name} PASS linear+hybrid {res} | {hres}')
    return exact(name, f'hybrid failed: {hres}')
names = sorted(os.path.basename(f)[:-4] for f in glob.glob(f'{inst}/c1_*.pkl'))
names = [n for n in names if n not in done and n.startswith(os.environ.get('ONLY', ''))]
names.sort(key=lambda n: (0 if n.endswith('_01111111') else 1, n))   # the far cells (slowest) first
print('cells to do', len(names), flush=True)
with ThreadPoolExecutor(P) as ex: list(ex.map(cell, names))
res = [l.split() for l in open(summ)]
ok = set(p[0] for p in res if len(p) > 1 and p[1] == 'PASS')
allc = set(os.path.basename(f)[:-4] for f in glob.glob(f'{inst}/c1_*.pkl'))
print('PASS', len(ok & allc), 'of', len(allc), 'cells', flush=True)
