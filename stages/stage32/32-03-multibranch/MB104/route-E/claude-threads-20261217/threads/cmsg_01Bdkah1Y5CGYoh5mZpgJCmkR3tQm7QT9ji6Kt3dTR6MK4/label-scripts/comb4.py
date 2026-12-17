exec(open('comb2.py').read().split("old=g['log_untransportable']")[0])
g['log_untransportable']=lu
for n,cst,Lb in [("C' (24), 19x",11,2*49/6*19),("C' + GB/matched",11+4*2,None),("Psi16, 19x",7,209.0),("Psi16 + GB",7,175.67),("Psi16 + GB + matched",11,149.0),("K_near + GB + matched",1,37.0)]:
    if Lb is None:
        import subprocess
        Lb=float(subprocess.run(['python3','-I','label/perbad_w.py'],capture_output=True,text=True).stdout.strip().splitlines()[-1].split('= ')[1].split(')')[0])
    print("%-24s a<=%d+%.2f M_bad   log10 bound/floor = %.2f/%.2f"%(n,cst,Lb/2,*bound(cst,Lb/2,seedless=1,c=c_new)))
