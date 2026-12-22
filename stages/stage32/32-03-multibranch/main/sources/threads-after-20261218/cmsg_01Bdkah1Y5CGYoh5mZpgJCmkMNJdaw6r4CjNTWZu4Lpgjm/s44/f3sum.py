from f3 import C3
def AD(La,Lb,c):
    A=sum(C3(s,t,c) for s in range(2,2*La-1,2) for t in range(2,2*Lb-1,2))
    D=sum(C3(s,t,c) for s in range(1,2*La,2) for t in range(1,2*Lb,2))
    return A,D
mn=None
rows=[]
for c in range(1,9):
  for La in range(1,25):
    for Lb in range(La,25):
      A,D=AD(La,Lb,c)
      rows.append((c,La,Lb,A,D,D-A))
      if A>D: print('VIOL',c,La,Lb,A,D)
print('checked',len(rows),'min D-A',min(r[5] for r in rows))
for c in (1,2,3,5):
  print('c=',c,' D-A table (La rows 1..10, Lb cols 1..10, La<=Lb):')
  for La in range(1,11):
    print('  ',[next(r[5] for r in rows if r[:3]==(c,La,Lb)) if Lb>=La else '.' for Lb in range(1,11)])
