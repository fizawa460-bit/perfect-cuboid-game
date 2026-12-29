(* Independent direct checks of B = prod (l-1)!/|Aut| (BAD-COUNT-3PT.md), written for this audit.
   One point of Lambda1 at x = infinity, the other parts of Lambda1 as poles C(x); Lambda2 over 0, Lambda3 over 1.
   f = k A(x)/C(x), A - C = k B(x). Normalize the first two roots of A to 0 and 1 (or, when C is empty and
   Lambda1 = (p-1,1), use f = P(x)/x with the triple root at 1). Count labelled solutions = dim of the quotient
   ring (standard monomials of a DegRevLex Groebner basis), in char 0 and in char p, after saturating by the
   non-degeneracy product. Divide by the number of labellings (|Aut| of each partition, and the choice of
   which part sits at infinity). Bad = N - g. *)
cnt2[p_,l1rest_,l2_,l3_]:=Module[{x,k,a,c,b,s,eqs,vars,gb,lead,bound,po,n=Total[l2],aa,cc,bb,nd,nv,rec,df},
aa=Join[{0,1},Array[a,Length[l2]-2]]; cc=Array[c,Length[l1rest]]; bb=Array[b,Length[l3]];
vars=Join[{s,k},Array[a,Length[l2]-2],cc,bb]; nv=Length[vars];
df[v_]:=Product[v[[i]]-v[[j]],{i,Length[v]},{j,i+1,Length[v]}];
po=Expand[k Product[(x-aa[[i]])^l2[[i]],{i,Length[l2]}] - Product[(x-cc[[i]])^l1rest[[i]],{i,Length[cc]}] - k Product[(x-bb[[i]])^l3[[i]],{i,Length[l3]}]];
nd=k df[aa] df[cc] df[bb] Product[aa[[i]]-cc[[j]],{i,Length[aa]},{j,Length[cc]}];
eqs=Join[Table[Coefficient[po,x,i],{i,0,n-1}],{s nd-1}];
gb=If[p==0,GroebnerBasis[eqs,vars,MonomialOrder->DegreeReverseLexicographic],GroebnerBasis[eqs,vars,MonomialOrder->DegreeReverseLexicographic,Modulus->p]];
lead=Map[First[First[CoefficientRules[#,vars,"DegreeReverseLexicographic"]]]&,gb];
bound=Table[Min[Cases[lead,v_/;Count[v,0]==nv-1&&v[[i]]>0:>v[[i]]]],{i,nv}];
rec[m_,i_]:=If[AnyTrue[lead,(Max[Flatten[{0,#[[i;;]]}]]==0||i>nv)&&AllTrue[m[[;;Min[i-1,nv]]]-#[[;;Min[i-1,nv]]],NonNegative]&],0,If[i>nv,1,Sum[rec[Append[m,e],i+1],{e,0,bound[[i]]-1}]]];
rec[{},1]];
(* Results (2026-12-29, Wolfram cloud kernel):
   p=7 (6,1)(3,2,1,1)(4,2,1)  [f=P/x form, triple root at 1]: labelled 24 / 12 -> N=12, g=6, bad 6; formula 1*3*2 = 6
   p=7 (4,2,1)(4,2,1)(3,3,1)  cnt2[.,{2,1},{4,2,1},{3,3,1}]: 12 / 4 -> N=6, g=2, bad 4; formula 2*2*1 = 4
   p=7 (3,3,1)(3,2,1,1)(6,1)  cnt2[.,{3,1},{3,2,1,1},{6,1}]: 24 / 12, labellings 4 -> N=6, g=3, bad 3; formula 1*3*1 = 3
   p=7 (3,2,2)(2,2,2,1)(6,1)  cnt2[.,{2,2},{2,2,2,1},{6,1}]: 12 / 0, labellings 12 -> N=1, g=0, bad 1; formula 1*1*1 = 1
   p=11 (10,1)(5,3,2,1)(3,3,1^5): timed out (240 s limit). *)
