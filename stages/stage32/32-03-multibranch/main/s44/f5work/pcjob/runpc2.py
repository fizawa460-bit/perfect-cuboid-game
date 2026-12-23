# 失敗した偶奇だけを、打ち切り段数 JS と検証器を変えて回し直す（途中から再開できる）。
# 使い方: python3 runpc2.py groups_rat7.pkl 並列数 上限秒 検証器 出力フォルダ JS 名前... (例 g1012_00000)
import sys, os, subprocess, pickle, resource
def _stk(): resource.setrlimit(resource.RLIMIT_STACK,(resource.RLIM_INFINITY,resource.RLIM_INFINITY))
from concurrent.futures import ThreadPoolExecutor
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
grp,P,TO,prove,od,JS=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),os.path.abspath(sys.argv[4]),sys.argv[5],sys.argv[6]
names=sys.argv[7:]
os.makedirs(od,exist_ok=True); sm=os.path.join(od,'summary.txt')
done={l.split()[0] for l in open(sm)} if os.path.exists(sm) else set()
todo=[n for n in names if n not in done]
os.environ['GRP']=grp; os.environ['JS']=JS
src=open('mkgrp2.py').read().replace("fn=f'/tmp/c_{name}_",f"fn=f'{od}/c_{{name}}_")
g={'__name__':'mk'}; exec(src,g)
def run(f):
    txt=f[:-4]+'.txt'; err=f[:-4]+'.err'
    subprocess.run([sys.executable,'export.py',f,txt],capture_output=True)
    try:
        r=subprocess.run([prove,txt,'1'],capture_output=True,text=True,timeout=TO,preexec_fn=_stk)
        if r.returncode<0: res_sig=f'signal {-r.returncode}'
        else: res_sig=''
        res=(r.stdout.strip().split('\n') or [''])[-1]
        pe=[l for l in r.stderr.split('\n') if l.startswith('pointex')]
        if pe: res+=' '+pe[-1]
        if res_sig: res=(res+' '+res_sig).strip()
        if 'bad 0' not in res: open(err,'w').write(r.stderr)
    except subprocess.TimeoutExpired: res='timeout'
    os.remove(f); os.remove(txt)
    name=os.path.basename(f)[2:-4]
    return name,res
for gid in sorted({n[1:5] for n in todo}):
    want={n for n in todo if n[1:5]==gid}
    files=[]
    for f in g['write']('g'+gid,g['G2'][int(gid)]):
        if os.path.basename(f)[2:-4] in want: files.append(f)
        else: os.remove(f)
    with ThreadPoolExecutor(P) as ex:
        for name,res in ex.map(run,files):
            with open(sm,'a') as fo: fo.write(f"{name} {res}\n")
            print(name,res,flush=True)
