from tgen import canon
def symtypes(p):
    m=(p-1)//2; out=set()
    for a in range(0,m+1):
        for b in range(0,m+1):
            c=p-1-a-b
            if 0<=c<=m: out.add(canon((a,a,b,b,c,c)))
    return sorted(out)
