# 自宅PC用: 新しい主張2 (b) の1次元の部分（線 h+2 の点 L と、壁 h の隣の点 L-(0,2), L-(2,0)）を厳密に検証する。
# 使い方: python3 runN1_pc.py 並列数 1問の上限秒 [検証器の実行ファイル]
# 出力: outN1/summaryN1.txt（1行1問: 名前 結果）。途中で止めても、もう一度実行すると済んだ問題は飛ばして続きから。
import sys, os, subprocess, glob
from concurrent.futures import ThreadPoolExecutor
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
P=int(sys.argv[1]); TO=int(sys.argv[2]); prove=os.path.abspath(sys.argv[3] if len(sys.argv)>3 else './prove')
od='outN1'; os.makedirs(od,exist_ok=True)
summ=f'{od}/summaryN1.txt'
done=set(l.split()[0] for l in open(summ)) if os.path.exists(summ) else set()
if not glob.glob(f'{od}/n_*.pkl') and len(done)<240:
    subprocess.run([sys.executable,'../c2N/mkN1.py',od],check=True)
env=dict(os.environ,MERGE='1')
def run(f):
    name=os.path.basename(f)[:-4]
    txt=f[:-4]+'.txt'; err=f[:-4]+'.err'
    subprocess.run([sys.executable,'export.py',f,txt],capture_output=True,env=env)
    try:
        r=subprocess.run([prove,txt,'1'],capture_output=True,text=True,timeout=TO)
        res=(r.stdout.strip().split('\n') or [''])[-1]
        if 'bad 0' not in res: open(err,'w').write(r.stderr)
    except subprocess.TimeoutExpired: res='timeout'
    with open(summ,'a') as fo: fo.write(f"{name} {res}\n")
    if 'bad 0' in res: os.remove(f)
    os.remove(txt)
    return name,res
todo=[f for f in sorted(glob.glob(f'{od}/n_*.pkl')) if os.path.basename(f)[:-4] not in done]
with ThreadPoolExecutor(P) as ex:
    for n,r in ex.map(run,todo): print(n,r,flush=True)
