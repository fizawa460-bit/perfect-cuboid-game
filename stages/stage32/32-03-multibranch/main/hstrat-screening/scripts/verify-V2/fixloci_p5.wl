(* VERIFY-V2: p=5 type (2,2;1,1,1,1), numeric-exact fixed loci (run in the Wolfram tool, stateless; paste whole file).
   Leg f = x N^2/D^2, N = x^2+n1 x+n0, D = x^2+d1 x+d0.
   sigma_c : z -> c/z (c in {i,-i,1,-1}).  sigma_c o f = f o tau forces tau(x)=a/x, D | (n0 x^2+n1 a x+a^2), N | (d0 x^2+d1 a x+a^2),
   giving a = c d0^2/n0^2, a^2 = n0 d0, d1 = n1 a/n0; parametrize n0=u^3, d0=c^2 u^5, d1 = c n1 u (bijective for u != 0).
   rot^2 : z -> -z  <=>  f odd  <=>  n1 = d1 = 0.   rot : z -> iz forces n0 = 0 (degenerate), so Fix(rot)=0.
   Impose double roots over two non-paired equator points (discriminants), remove the gcd (degenerate components u=0, N=D, Res(N,D)=0),
   resultant in n1, roots in u, common n1, then check every candidate (nondegenerate, all 4 critical values in B, type). *)
Bpts = {1, I, -1, -I};
check[{n0v_, n1v_, d0v_, d1v_}] := Module[{N1, D1, R, rts, vals, f, ok},
  N1 = x^2 + n1v x + n0v; D1 = x^2 + d1v x + d0v; f = x N1^2/D1^2;
  R = Expand[N1 D1 + 2 x (D[N1, x] D1 - N1 D[D1, x])];
  ok = Abs[Resultant[N1, D1, x]] > 10^-40 && Abs[n0v] > 10^-40 && Abs[d0v] > 10^-40 &&
       Abs[Discriminant[N1, x]] > 10^-40 && Abs[Discriminant[D1, x]] > 10^-40 && Abs[Discriminant[R, x]] > 10^-40;
  If[! ok, Return["degenerate"]];
  rts = x /. NSolve[R == 0, x, WorkingPrecision -> 120]; vals = f /. x -> # & /@ rts;
  If[Max[Min[Abs[# - Bpts]] & /@ vals] > 10^-30, Return["values"]];
  Table[Count[vals, v_ /; Abs[v - b] < 10^-30], {b, Bpts}]];
run[c_, b1_, b2_] := Module[{sgn, N1, D1, P1, P2, g, Q1, Q2, r, fr, legs},
  sgn = If[c^2 == -1, -1, 1];
  N1 = x^2 + n1 x + u^3; D1 = x^2 + c n1 u x + sgn u^5;
  P1 = Discriminant[x N1^2 - b1 D1^2, x]; P2 = Discriminant[x N1^2 - b2 D1^2, x];
  g = PolynomialGCD[P1, P2, Extension -> I]; Q1 = Cancel[P1/g]; Q2 = Cancel[P2/g];
  r = Resultant[Q1, Q2, n1];
  fr = Select[FactorList[r, Extension -> I], Exponent[#[[1]], u] >= 1 &];
  legs = Flatten[Table[Module[{us = u /. NSolve[fq[[1]] == 0, u, WorkingPrecision -> 250]},
     Flatten[Table[Module[{q1 = Q1 /. u -> uu, q2 = Q2 /. u -> uu, ns, sel},
        ns = n1 /. NSolve[q1 == 0, n1, WorkingPrecision -> 200];
        sel = Select[ns, Abs[q2 /. n1 -> #] < 10^-40 Max[1, Abs[#]]^6 &];
        {Exponent[fq[[1]], u], uu, #, check[{uu^3, #, sgn uu^5, c # uu}]} & /@ sel], {uu, us}], 1]], {fq, fr}], 1];
  legs = Select[legs, ListQ[#[[4]]] &];
  legs = DeleteDuplicates[legs, Abs[#1[[2]] - #2[[2]]] + Abs[#1[[3]] - #2[[3]]] < 10^-50 &];
  {Tally[#[[4]] & /@ legs], Count[legs, l_ /; Abs[l[[3]]] < 10^-50]}];
{run[I, 1, -1], run[-I, 1, I], run[1, 1, I], run[-1, 1, I]}
(* output 2026-12-25: i/z: {{1,1,1,1},40} (8 with n1=0); -i/z: {{1,1,1,1},40} (8 with n1=0);
   1/z: no 1111 legs, 8 legs of type (2,1,0,1); -1/z: no 1111 legs, 8 legs of type (1,2,1,0).
   rot^2 (separate run, GroebnerBasis eliminating d0 from the two discriminants with saturation t n0 d0 (n0-d0)=1):
   eliminant of degree 8 in n0, irreducible over Q(i), monic constant term -19683/30517578125 = -3^9 5^-15 -> Fix(rot^2)=8,
   product of the 8 n0 = -3^9 * 5^-15. *)
