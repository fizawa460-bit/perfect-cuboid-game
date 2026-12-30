import os,sys,pickle
os.environ.setdefault('RR','5'); os.environ.setdefault('SBOUND','1'); os.environ.setdefault('RHOLE','1')
g={'__name__':'x'}; exec(open(sys.argv[1]).read(),g)
sh,ex=pickle.load(open(sys.argv[2]+'.shapes.pkl','rb'))
keys=[k for k in sorted(sh) if 'sh:Z:Z' in k]
for k in keys:
    c=ex[k]
    if sys.argv[4] not in repr(c[4]): continue
    dz=[x for x in c[4] if x[1]=='Z/Z'][0][3]
    if dz!=int(sys.argv[5]): continue
    r=g['analyze'](c,sys.argv[3],True)
    print(k[:60]); print(r)
