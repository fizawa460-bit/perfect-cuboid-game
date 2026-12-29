(* Check that the two elliptic curves behind the n=6 mirror layers (0,2,0,3,2,3) and (0,2,0,3,3,2)
   are both 2-isogenous to the curve branched at {inf,-1,i,-i} (j = 128). Run in any Wolfram kernel. *)
jinv[l_] := 256 (l^2 - l + 1)^3/(l^2 (l - 1)^2);
cr[a_, b_, c_, d_] := If[a === Infinity, (c - b)/(d - b), (c - a) (d - b)/((c - b) (d - a))];
mu2[z_, a_, b_] := If[z === Infinity, 1, (z - a)/(z - b)];
(* h: double cover branched at a,b (sent to 0,inf, then y^2); E_Q = curve branched at h^-1(p) and h^-1(q) *)
conf2[a_, b_, p_, q_] := Module[{s1 = Sqrt[mu2[p, a, b]], s2 = Sqrt[mu2[q, a, b]]},
   RootReduce[jinv[(s2 - s1)^2/(s2 + s1)^2]]];
Phi2[x_, y_] := x^3 + y^3 - x^2 y^2 + 1488 (x^2 y + x y^2) - 162000 (x^2 + y^2) + 40773375 x y + 8748000000 (x + y) - 157464000000000;
jt = conf2[-1, -I, Infinity, I];   (* layer t    = (0,2,0,3,2,3): h branched at -1,-i; g branched over h^-1(inf), h^-1(i) *)
jc = conf2[-1, I, Infinity, -I];   (* layer c(t) = (0,2,0,3,3,2): h branched at -1, i; g branched over h^-1(inf), h^-1(-i) *)
j0 = Simplify[jinv[cr[Infinity, -1, I, -I]]];
{jt, jc, j0, Simplify[Phi2[jt, j0]], Simplify[Phi2[jc, j0]], Simplify[Phi2[jt, jc]] != 0}
(* output: {-11528+118792 I, -11528-118792 I, 128, 0, 0, True} *)
