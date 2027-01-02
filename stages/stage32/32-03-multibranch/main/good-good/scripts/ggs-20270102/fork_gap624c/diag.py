import sys,pickle,numpy as np
sys.argv=['mono3.py','0,2,1,2,2,3','0','/tmp/x.pkl','0']
src=open('/tmp/gg2/fork_gap624c/mono3.py').read()
src=src[:src.index('t0=time.time(); log=')]
exec(src)
import track2
sols=[np.array(z) for z in pickle.load(open('/tmp/gg2/fork_gap624c_data/mono_021223.pkl','rb'))['sols']]
Z,fix,fv=build(sols)
Z,res=newton(T,Z,W0,fix,fv,it=8)
c,d=2,3
# instrument: record max|Pz| over the path per solution
orig=track2.FJw
mx=np.zeros(len(Z))
Zr,alive=track2.track_path(T,Z.copy(),fix,fv,c,loop_path(c,d))
print('alive',alive.sum(),len(alive))
print('max|z| final alive',np.abs(Zr[alive][:,:NP]).max(1).round(1)[:20])
print('max|z| final dead',np.abs(Zr[~alive][:,:NP]).max(1).round(1)[:30])
Ls=track2.LAST
dead=~alive
print('s of dead',Ls['s'][dead].round(3)); print('it',Ls['it'],'alive-but-not-done',(Ls['alive']&~Ls['done']).sum())
