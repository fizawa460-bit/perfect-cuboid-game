import sys,pickle
name=sys.argv[1]; DPS=int(sys.argv[2])
o=pickle.load(open(f'o7_{name}_{DPS}.pkl','rb'))
flat=[(r[2][0],r[1]) for r in o if r and r[0]=='ok']
pickle.dump(flat,open(f'h7_{name}_{DPS}.pkl','wb')); print(name,'first canonical entries',len(flat))
