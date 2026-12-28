(* Run in Wolfram (used via the Wolfram tool, 2026-12-25). p=5 type 1111: factor prod(T-n0) over Q(i), 2-adic/3-adic/(2±i)-adic Newton polygons per factor *)
s=Import["https://raw.githubusercontent.com/fizawa460-bit/perfect-cuboid-game/main/stages/stage32/32-03-multibranch/MB104/route-E/e48/polys/poly_5_1111.gp","Text"];
P=ToExpression[StringReplace[s,{"\n"->"",";"->""}]];
fi=Select[First/@FactorList[P,Extension->I],Exponent[#,x]>0&];   (* degrees 8,16,16,84 *)
vint[n_,pi_]:=Module[{m=n,k=0},If[m==0,Infinity,While[IntegerQ[Re[m/pi]]&&IntegerQ[Im[m/pi]],m=m/pi;k++];k]];
vq[z_,pi_]:=Module[{d},If[z===0,Infinity,d=LCM[Denominator[Re[z]],Denominator[Im[z]]];vint[z d,pi]-vint[d,pi]]];
np[f_,pi_]:=Module[{cl=CoefficientList[f,x],pts,hull={}},
 pts=Select[Table[{k-1,vq[cl[[k]],pi]},{k,Length[cl]}],#[[2]]=!=Infinity&];
 Do[While[Length[hull]>=2&&((hull[[-1,2]]-hull[[-2,2]])*(pt[[1]]-hull[[-2,1]])>=(pt[[2]]-hull[[-2,2]])*(hull[[-1,1]]-hull[[-2,1]])),hull=Most[hull]];AppendTo[hull,pt],{pt,pts}];
 Table[{-(hull[[j+1,2]]-hull[[j,2]])/(hull[[j+1,1]]-hull[[j,1]]),hull[[j+1,1]]-hull[[j,1]]},{j,Length[hull]-1}]];  (* {v(root), count} *)
norm[f_]:=Expand[f/Coefficient[f,x,Exponent[f,x]]];
{a,b}=Select[fi,Exponent[#,x]==16&];
{norm[a/.x->-x]===norm[b], norm[a/.Complex[u_,v_]:>Complex[u,-v]]===norm[b]}   (* True, True *)
Table[{Exponent[g,x],Table[{pi,np[g,pi]},{pi,{2+I,2-I,3}}]},{g,fi}]
