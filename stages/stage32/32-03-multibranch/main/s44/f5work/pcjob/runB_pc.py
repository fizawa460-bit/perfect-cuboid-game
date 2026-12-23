# 自宅PC用: 主張2 の (B)（1次元の部分）を厳密に検証する。
# 使い方: python3 runB_pc.py 軸(s|t) 並列数 1問の上限秒 [検証器の実行ファイル]
# 出力: outB_軸/summaryB.txt（1行1問: 名前 結果）と失敗・打ち切りの .err
import sys, os, subprocess, glob
from concurrent.futures import ThreadPoolExecutor
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
ax=sys.argv[1]; P=int(sys.argv[2]); TO=int(sys.argv[3]); prove=os.path.abspath(sys.argv[4] if len(sys.argv)>4 else './prove')
od=f'outB_{ax}'; os.makedirs(od,exist_ok=True)
subprocess.run([sys.executable,'mkc2B.py',ax,od],check=True)
env=dict(os.environ,MERGE='1')
def run(f):
    txt=f[:-4]+'.txt'; err=f[:-4]+'.err'
    subprocess.run([sys.executable,'export.py',f,txt],capture_output=True,env=env)
    try:
        r=subprocess.run([prove,txt,'1'],capture_output=True,text=True,timeout=TO)
        res=(r.stdout.strip().split('\n') or [''])[-1]
        if 'bad 0' not in res: open(err,'w').write(r.stderr)
    except subprocess.TimeoutExpired: res='timeout'
    os.remove(f); os.remove(txt)
    name=os.path.basename(f)[:-4]
    with open(f'{od}/summaryB.txt','a') as fo: fo.write(f"{name} {res}\n")
    return name,res
with ThreadPoolExecutor(P) as ex:
    for n,r in ex.map(run,sorted(glob.glob(f'{od}/b_*.pkl'))): print(n,r,flush=True)
