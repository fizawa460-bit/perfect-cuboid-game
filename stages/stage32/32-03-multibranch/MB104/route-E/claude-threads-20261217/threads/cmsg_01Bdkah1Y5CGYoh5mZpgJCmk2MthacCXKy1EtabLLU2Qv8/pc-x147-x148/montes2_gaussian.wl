(* order-2 Montes-lite over Q_l(i), l inert (l = 3 mod 4) *)
hull[pts_]:=Module[{h={pts[[1]]}},Do[While[Length[h]>=2&&(h[[-1,2]]-h[[-2,2]])*(pt[[1]]-h[[-2,1]])>=(pt[[2]]-h[[-2,2]])*(h[[-1,1]]-h[[-2,1]]),h=Most[h]];AppendTo[h,pt],{pt,Rest[pts]}];h];
gv[c_]:=Module[{re,im,d,a,b},If[c===0,Return[Infinity]];{re,im}=ReIm[c];d=LCM[Denominator[re],Denominator[im]];a=re d;b=im d;Min[If[a==0,Infinity,IntegerExponent[a,l]],If[b==0,Infinity,IntegerExponent[b,l]]]-IntegerExponent[d,l]];
res[c_]:=Module[{re,im,d,di},{re,im}=ReIm[c];d=LCM[Denominator[re],Denominator[im]];di=PowerMod[d,-1,l];ff[{Mod[re d di,l],Mod[im d di,l]}]];
lift[el_]:=Module[{cs=PadRight[el["Coefficients"],2]},cs[[1]]+cs[[2]] I];
ord2[f_,h_,e0_,xi_,m_]:=Module[{phi2,rem=f,ak={},qq,aa,ab,pts,hl,out={},AA,BB},
  phi2=x^e0-lift[xi] l^h;
  Do[{rem,qq}=PolynomialQuotientRemainder[rem,phi2,x]; AppendTo[ak,qq],{k,0,m}];
  {AA,BB}=Last[ExtendedGCD[e0,h]];
  pts=Table[Module[{cl=CoefficientList[ak[[k+1]],x],ws,j0,w},
      If[cl==={}||ak[[k+1]]===0,{k,Infinity,0},
      ws=Table[gv[cl[[j+1]]]+j h/e0,{j,0,Length[cl]-1}]; w=Min[ws]; j0=First@FirstPosition[ws,w]-1;
      {k,w,res[cl[[j0+1]]/l^gv[cl[[j0+1]]]]*xi^Mod[AA j0-BB gv[cl[[j0+1]]],l^2-1]}]],{k,0,m}];
  pts=Select[pts,#[[2]]<Infinity&];
  hl=hull[pts[[All,;;2]]];
  Do[Module[{a=hl[[j]],b=hl[[j+1]],len,lam,e,e2,RR,fl},
     len=b[[1]]-a[[1]]; lam=-(b[[2]]-a[[2]])/len;
     If[lam<=h/e0,Continue[]];
     e=LCM[e0,Denominator[lam]]; e2=e/e0;
     RR=Sum[With[{pt=SelectFirst[pts,#[[1]]==k&,{k,Infinity,0}]},If[Mod[k-a[[1]],e2]==0&&pt[[2]]==a[[2]]-lam (k-a[[1]]),pt[[3]] y^((k-a[[1]])/e2),0]],{k,a[[1]],b[[1]]}];
     fl=Select[FactorList[RR],Exponent[#[[1]],y]>0&];
     Do[AppendTo[out,{If[fe[[2]]==1,{"e=",e},{"e>=",e,"m",fe[[2]],"d",Exponent[fe[[1]],y]}],fe[[2]] Exponent[fe[[1]],y] e2 e0}],{fe,fl}]],{j,Length[hl]-1}];
  out];
info[f_,pos_,dep_]:=Module[{co=CoefficientList[f,x],pts,h,out={}},
  pts=Select[Table[{k-1,gv[co[[k]]]},{k,Length[co]}],#[[2]]<Infinity&];
  h=hull[pts];
  Do[Module[{a=h[[j]],b=h[[j+1]],len,r,e0,resid,fl},
    len=b[[1]]-a[[1]]; r=-(b[[2]]-a[[2]])/len; e0=Denominator[r];
    If[pos&&r<=0,Continue[]];
     resid=Sum[With[{c=co[[k+1]],t=a[[2]]-r*(k-a[[1]])},If[c=!=0&&IntegerQ[t]&&gv[c]==t,res[c/l^t]*y^((k-a[[1]])/e0),0]],{k,a[[1]],b[[1]]}];
     fl=Select[FactorList[resid],Exponent[#[[1]],y]>0&];
     Do[With[{phi=fl1[[1]],ee=fl1[[2]],d=Exponent[fl1[[1]],y]},
       Which[ee==1, AppendTo[out,{If[e0==1,"u",{"e=",e0}],d*e0}],
         e0==1&&d==1&&dep>0, Module[{rt,c0,g},
            rt=-Coefficient[phi,y,0]/Coefficient[phi,y,1]; c0=lift[rt];
            g=Expand[f/.x->l^r*(c0+x)]; out=Join[out,info[g,True,dep-1]]],
         e0>1&&d==1, Module[{o2=ord2[f,r e0,e0,-Coefficient[phi,y,0]/Coefficient[phi,y,1],ee]},
            If[Total[o2[[All,2]]]!=ee e0, AppendTo[o2,{{"lost2",e0},ee e0-Total[o2[[All,2]]]}]]; out=Join[out,o2]],
         True, AppendTo[out,{{If[e0==1,"?",{"e>=",e0}],"resdeg",d,"mult",ee},ee*d*e0}]]],{fl1,fl}]],{j,Length[h]-1}];
  out];
run[pol_,ll_]:=(l=ll; ff=FiniteField[l,#^2+1&]; Normal@GroupBy[info[pol,False,8],First->Last,Total]);
