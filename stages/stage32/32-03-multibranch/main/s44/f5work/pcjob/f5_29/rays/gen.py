import sys,os,subprocess
PC=sys.argv[1]; OD=sys.argv[2]; JS=sys.argv[3]; names=sys.argv[4:]
os.chdir(PC); sys.path.insert(0,PC)
os.environ['GRP']='groups_rat7.pkl'; os.environ['JS']=JS
src=open('mkgrp2.py').read().replace("fn=f'/tmp/c_{name}_",f"fn=f'{OD}/c_{{name}}_")
g={'__name__':'mk'}; exec(src,g)
for gid in sorted({n[1:5] for n in names}):
    for f in g['write']('g'+gid,g['G2'][int(gid)]):
        if os.path.basename(f)[2:-4] in names:
            subprocess.run([sys.executable,'export.py',f,f[:-4]+'.txt']); print(f)
        os.remove(f)
