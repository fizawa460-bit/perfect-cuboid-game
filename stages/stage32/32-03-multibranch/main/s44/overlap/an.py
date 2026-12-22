import re,sys
rows=[]
for l in open(sys.argv[1]):
    d=dict(re.findall(r'(\w+)=(-?\d+)',l.split(']')[1]))
    d={k:int(v) for k,v in d.items()}; d['h']=l.split(' A=')[0]; rows.append(d)
c1=0
for d in rows:
    inv0=d['inv']-d['J']
    if d['ovl']>inv0:
        c1+=1; print("EXC",d['h'],"ovl",d['ovl'],"inv0",inv0,"J",d['J'],"A",d['A'],"D",d['D'])
print(len(rows),"ovl>inv0:",c1, "ovl>inv:",sum(d['ovl']>d['inv'] for d in rows))
