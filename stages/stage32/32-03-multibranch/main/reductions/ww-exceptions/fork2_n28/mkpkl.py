# shapes_<row>_<r>.txt -> sh_<row>_<r>.shapes.pkl (format used by filled*.py / mmcheck5.py)
import ast,pickle,sys
row,r=sys.argv[1],sys.argv[2]
sh={};ex={}
for i,line in enumerate(open('shapes_%s_%s.txt'%(row,r))):
    v,s1,s2,edges,S,ns=ast.literal_eval(line)
    k='%s#%d %s'%('sh:Z:Z' if v=='open-MM' else v,i,str(S))
    sh[k]=1; ex[k]=(s1,s2,edges,None,S,ns)
pickle.dump((sh,ex),open('sh_%s_%s.shapes.pkl'%(row,r),'wb'))
