# Independent re-check of the p=11 (0,1,4,5) layer polynomial G (../../p11-layers/data/G_b4.json.gz):
# reduce G mod the degree-1 primes (17, i->4) and (29, i->17) of Z[i] and write Wolfram files that factor it
# with FactorList[..., Modulus->l] (a different tool from python-flint used in p11-layers/scripts/verify_irred.py).
# usage: python3 -I p11_irred_wolfram.py ../../p11-layers/data/G_b4.json.gz   -> G_mod17.wl, G_mod29.wl
import gzip, json, sys
g=json.load(gzip.open(sys.argv[1])); RE=[int(x) for x in g['re']]; IM=[int(x) for x in g['im']]
for l,s in [(17,4),(29,17)]:
    assert (s*s+1)%l==0
    co=[(a+b*s)%l for a,b in zip(RE,IM)]
    assert co[-1]!=0
    open(f'G_mod{l}.wl','w').write("c={%s}; p=FromDigits[Reverse[c],T]; fl=FactorList[p,Modulus->%d]; "
      "{Exponent[p,T], Sort[Exponent[#[[1]],T]&/@Rest[fl]], Union[Last/@Rest[fl]], PolynomialGCD[p,D[p,T],Modulus->%d]}\n"%(','.join(map(str,co)),l,l))
def subsets(L):
    S={0}
    for d in L: S|={x+d for x in S}
    return S
A=[2,12,81,449,556]; B=[13,21,41,127,898]   # Wolfram output, see p11_irred_wolfram.log
print("common subset sums:",sorted(subsets(A)&subsets(B)))
