# 自宅PC用: 主張1（壁の外で Δ>=0）を、まとめた組（悪い構造73個＋良い構造67個、groups_comb.pkl の 2000）について
# 2次元を2次式で正確に数える検証器で確かめる。Python 標準ライブラリだけ（numpy があれば速い）。
# 使い方: python3 run1x_pc.py 並列数
# 出力: out1x/summary.txt（1行1問、"fail 0 left 0" なら通過）。止めても再実行で続きから（保存点つき）。
import sys, os, subprocess, glob
from concurrent.futures import ThreadPoolExecutor
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
P=int(sys.argv[1]) if len(sys.argv)>1 else 2
od='out1x'; os.makedirs(od,exist_ok=True); summ=f'{od}/summary.txt'
c1x=os.path.join(here,'..','c1x')
if len(glob.glob(f'{od}/*.pkl'))<192:
    subprocess.run([sys.executable,os.path.join(c1x,'mkC1b.py'),os.path.join(here,'groups_comb.pkl'),'2000',od],check=True)
done=set(l.split()[0] for l in open(summ) if 'fail 0 left 0' in l) if os.path.exists(summ) else set()
def run(f):
    r=subprocess.run([sys.executable,os.path.join(c1x,'run1x.py'),os.path.abspath(f)],capture_output=True,text=True)
    line=(r.stdout.strip().split('\n') or [''])[-1] if r.returncode==0 else os.path.basename(f)[:-4]+' ERROR '+(r.stderr.strip().split('\n') or [''])[-1]
    with open(summ,'a') as fo: fo.write(line+'\n')
    return line
todo=[f for f in sorted(glob.glob(f'{od}/c1_*.pkl')) if os.path.basename(f)[:-4] not in done]
with ThreadPoolExecutor(P) as ex:
    for line in ex.map(run,todo): print(line,flush=True)
