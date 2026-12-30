"""For a layer whose G is too big for GitHub: write G mod l (re and im separately) for the primes of
modfac_cert.json, plus the sha256 of the full G_b4.json. usage: python make_gmod.py <layer dir> <out G_mod.json.gz>"""
import json, gzip, hashlib, sys, os
d,out=sys.argv[1],sys.argv[2]
raw=open(os.path.join(d,'G_b4.json'),'rb').read(); h=hashlib.sha256(raw).hexdigest()
g=json.loads(raw); RE=[int(x) for x in g['re']]; IM=[int(x) for x in g['im']]
ls=sorted({c[0] for c in json.load(open(os.path.join(d,'modfac_cert.json')))['reductions']})
t=os.path.basename(os.path.normpath(d))[1:]
json.dump({'what':'G = L*prod(T-b4) over the p=11 layer (%s), degree %d, reduced mod l (re and im separately), for the primes of modfac_cert.json. The full G is too big for GitHub; its sha256 is given.'%(','.join(t),len(RE)-1),
           'L':g['L'],'degree':len(RE)-1,'sha256_of_G_b4.json':h,
           'digits_of_largest_coefficient':max(len(str(abs(v))) for v in RE+IM),
           'mod':{str(l):{'re':[a%l for a in RE],'im':[b%l for b in IM]} for l in ls}},gzip.open(out,'wt'))
print(t,h,ls)
