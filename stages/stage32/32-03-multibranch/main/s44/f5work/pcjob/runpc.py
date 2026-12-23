# 自宅PC用: 面5つの組を 32 通りの偶奇すべてで厳密検証する（途中で止めない）。
# 使い方: python runpc.py groups_rat7.pkl 並列数 1回の上限秒 [組番号 ...]
# 出力: out/summary.txt（1行1偶奇: 組 偶奇 結果）と、失敗した偶奇の out/c_g{組}_{偶奇}.err
import sys, os, subprocess, pickle, glob
from concurrent.futures import ThreadPoolExecutor
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
grp=sys.argv[1]; P=int(sys.argv[2]); TO=int(sys.argv[3])
G,_=pickle.load(open(grp,'rb'))
ids=[int(x) for x in sys.argv[4:]] or sorted(G)
os.makedirs('out',exist_ok=True)
prove=os.path.join(here,'prove.exe' if os.name=='nt' else 'prove')
src=open('mkgrp2.py').read().replace("fn=f'/tmp/c_{name}_","fn=f'out/c_{name}_")
os.environ['GRP']=grp; os.environ.setdefault('JS','40'); os.environ.setdefault('MERGE','1')
def make(gid):
    g={'__name__':'mk'}; exec(src,g)
    return g['write']('g'+str(gid),g['G2'][gid])
def run(f):
    txt=f[:-4]+'.txt'; err=f[:-4]+'.err'
    subprocess.run([sys.executable,'export.py',f,txt],capture_output=True)
    try:
        r=subprocess.run([prove,txt,'1'],capture_output=True,text=True,timeout=TO)
        res=(r.stdout.strip().split('\n') or [''])[-1]
        if 'bad 0' not in res: open(err,'w').write(r.stderr)
    except subprocess.TimeoutExpired:
        res='timeout'
    os.remove(f); os.remove(txt)
    name=os.path.basename(f)[2:-4]
    with open('out/summary.txt','a') as fo: fo.write(f"{name} {res}\n")
    return name,res
jobs=[]
for gid in ids: jobs+=make(gid)
with ThreadPoolExecutor(P) as ex:
    for name,res in ex.map(run,jobs): print(name,res,flush=True)
