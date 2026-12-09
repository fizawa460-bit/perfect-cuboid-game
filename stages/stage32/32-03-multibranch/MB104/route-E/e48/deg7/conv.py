import sys,pickle
name=sys.argv[1]; DPS=int(sys.argv[2])
o=pickle.load(open(f'o7_{name}_{DPS}.pkl','rb'))
flat=[]
for r in o:
    if r and r[0]=='ok':
        for c in r[2]: flat.append((c,r[1]))
pickle.dump(flat,open(f'h7_{name}_{DPS}.pkl','wb')); print(name,'canonical entries',len(flat))
