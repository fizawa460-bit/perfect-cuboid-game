jfrom[per_]:=Module[{p1=per[[All,1]],p2=per[[All,2]],b1,b2,crd,den,Mi,U,Hh,K,z,z1,z2,cz,den2,H,w1,w2,tau},
  b1=First[MaximalBy[p1,Abs]];b2=First[MaximalBy[p1,Abs[Im[#/b1]] Abs[#]&]];
  crd=Table[LinearSolve[{{Re[b1],Re[b2]},{Im[b1],Im[b2]}},{Re[p],Im[p]}],{p,p1}];
  crd=Map[Rationalize[#,10^-24]&,crd,{2}];den=LCM@@Denominator[Flatten[crd]];
  Mi=den Transpose[crd];{U,Hh}=HermiteDecomposition[Transpose[Mi]];
  K=U[[Flatten[Position[Map[Norm,Hh],0]]]];
  z=Select[K.p2,Abs[#]>10^-10&];
  z1=First[MaximalBy[z,Abs]];z2=First[MaximalBy[z,Abs[Im[#/z1]] Abs[#]&]];
  cz=Table[LinearSolve[{{Re[z1],Re[z2]},{Im[z1],Im[z2]}},{Re[q],Im[q]}],{q,z}];
  cz=Map[Rationalize[#,10^-24]&,cz,{2}];den2=LCM@@Denominator[Flatten[cz]];
  H=Last[HermiteDecomposition[den2 cz]];
  w1=(H[[1,1]] z1+H[[1,2]] z2)/den2;w2=(H[[2,1]] z1+H[[2,2]] z2)/den2;
  tau=w2/w1;If[Im[tau]<0,tau=-tau];
  {den,den2,Length[K],N[1728 KleinInvariantJ[tau],42]}];
one[rec_,wpi_:52,pg_:42]:=Module[{n,ys,odd0,a0,b0,c0,kd,m0,K,av,bv,cv,P,Q,gg,eqs,vars,sol,rr,W,dd,mobf,sp,res,R,sg,J,per,wp=72,t},
{n,ys,odd0,a0,b0,c0,kd,m0}=rec[[1;;8]];K=Length[c0];
a0=SetPrecision[a0,wp];b0=SetPrecision[b0,wp];c0=SetPrecision[c0,wp];m0=SetPrecision[m0,wp];
av=Array[AA,n+1,0];bv=Array[BB,n+1,0];cv=Table[If[k<=3,c0[[k]],CC[k]],{k,K}];
P[x_]:=av.x^Range[0,n];Q[x_]:=bv.x^Range[0,n];
gg[y_,x_]:=Switch[y,0,P[x],1,-Q[x],2,P[x]-Q[x],3,P[x]+Q[x],4,P[x]-I Q[x],5,P[x]+I Q[x]];
SeedRandom[1];rr=SetPrecision[RandomReal[{-1,1},2n+2],wp];
eqs=Join[Flatten[Table[{(gg[ys[[k]],t]/.t->cv[[k]])==0,(D[gg[ys[[k]],t],t]/.t->cv[[k]])==0},{k,K}]],{rr.Join[av,bv]==rr.Join[a0,b0]}];
vars=Join[av,bv,Table[CC[k],{k,4,K}]];
sol=Quiet[FindRoot[eqs,Transpose[{vars,Join[a0,b0,c0[[4;;]]]}],WorkingPrecision->wp,MaxIterations->100]];
res=Max[Abs[(eqs/.Equal->Subtract)/.sol]];
mobf[z_]:=(z-SetPrecision[0.3137+0.2718 I,wp])/(z-SetPrecision[-0.5772+1.4142 I,wp]);
W=Table[mobf[t/.Quiet[FindRoot[(gg[o[[1]],t]/.sol)==0,{t,SetPrecision[o[[2]],wp]},WorkingPrecision->wp]]],{o,odd0}];
dd=mobf[cv[[kd]]/.sol];
sp[a_,m_,oth_]:=Module[{c=m-a,g,s0,f1,f2,u},
  g=c/(a-oth);s0=Sqrt[Times@@(a-oth)];
  f1=NIntegrate[2 Sqrt[c] (a+c u^2-dd)/(s0 Times@@Sqrt[1+g u^2]),{u,0,1},WorkingPrecision->wpi,PrecisionGoal->pg,MaxRecursion->40];
  f2=NIntegrate[2 Sqrt[c]/(s0 Times@@Sqrt[1+g u^2]),{u,0,1},WorkingPrecision->wpi,PrecisionGoal->pg,MaxRecursion->40];
  {Sqrt[c] s0 Times@@Sqrt[1+g],f1,f2}];
R=Table[sp[W[[j]],m0,Delete[W,j]],{j,6}];
sg=Table[If[Abs[R[[j,1]]-R[[1,1]]]<Abs[R[[j,1]]+R[[1,1]]],1,-1],{j,6}];
J=Table[sg[[j]] R[[j,{2,3}]],{j,6}];
per=Flatten[Table[2 (J[[j]]-J[[k]]),{j,5},{k,j+1,6}],1];
{N[res,3],Min[Abs[Flatten[Table[W[[i]]-W[[k]],{i,6},{k,i+1,6}]]]],jfrom[per]}];
