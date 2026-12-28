import sys,pickle,subprocess
from fractions import Fraction as Fr
G=pickle.load(open('C:/Users/fizaw/claudework/pr1963_n1/stages/stage32/32-03-multibranch/main/s44/f5work/pcjob/groups_comb.pkl','rb'))[0][2000]
pts=[l for l in sys.stdin.read().strip().split('\n')]
out=subprocess.run(['wsl','bash','-c','cd /mnt/c/Users/fizaw/claudework/pr1963_local_out/diag && ./fev ev.txt'],input='\n'.join(pts)+'\n',capture_output=True,text=True).stdout
for l in out.strip().split('\n'):
    a,b=l.split(':',1)
    d=sum(G.get(int(x.split(':')[0]),0)*int(x.split(':')[1]) for x in b.split())
    print(a.strip(),'Delta',d)
