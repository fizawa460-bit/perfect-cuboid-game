# 自宅PC用: 新しい主張2の2次元の部分を厳密に検証する（Python だけ、標準ライブラリのみ）。
# 使い方: python3 run2d_pc.py 種類(b|k) 並列数
#   b: (b) の2次元の部分（線 h+2 の点と壁の隣の点、240問）
#   k: 角の2次元の部分（軸の点と壁の点1つ、c3>=6、s・t 軸で160問ほど）
# 出力: out2d_種類/summary.txt（1行1問）。途中で止めても、もう一度実行すれば済んだ問題は飛ばし、途中の問題も保存点から再開。
import sys, os, subprocess, glob
from concurrent.futures import ThreadPoolExecutor
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
kind=sys.argv[1]; P=int(sys.argv[2])
od=f'out2d_{kind}'; os.makedirs(od,exist_ok=True); summ=f'{od}/summary.txt'
c2n=os.path.join(here,'..','c2N')
if not glob.glob(f'{od}/*.pkl'):
    if kind=='b': subprocess.run([sys.executable,os.path.join(c2n,'mkN2.py'),od],check=True)
    else:
        for ax in 'st': subprocess.run([sys.executable,os.path.join(c2n,'mkC2.py'),ax,od],check=True)
done=set(l.split()[0] for l in open(summ)) if os.path.exists(summ) else set()
def run(f):
    r=subprocess.run([sys.executable,os.path.join(c2n,'run2d.py'),os.path.abspath(f)],capture_output=True,text=True,cwd=c2n)
    line=(r.stdout.strip().split('\n') or [''])[-1] if r.returncode==0 else os.path.basename(f)[:-4]+' ERROR '+r.stderr.strip().split('\n')[-1]
    with open(summ,'a') as fo: fo.write(line+'\n')
    return line
todo=[f for f in sorted(glob.glob(f'{od}/*.pkl')) if os.path.basename(f)[:-4] not in done]
with ThreadPoolExecutor(P) as ex:
    for line in ex.map(run,todo): print(line,flush=True)
