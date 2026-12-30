(* C ping-pong at the other embeddings of the trace field, using only SO(3) traces (Fricke normal form). GGS-RIGID-SMALL 6.3 *)
WP = 300; TH = 200;
c5 = (3 + Sqrt[5])/8; c5b = (3 - Sqrt[5])/8;
o = Array[x, {3, 3}];
pat["L"] = {{1,1},{1,2},{2,1}}; pat["split"] = {{1,1},{1,2},{2,3}}; pat["diag"] = {{1,1},{2,2},{3,3}};
solve[nm_, tg_] := NSolve[Join[Flatten[Table[(Transpose[o].o)[[i, j]] == IdentityMatrix[3][[i, j]], {i, 3}, {j, i, 3}]], MapThread[If[#2 === 0, (x @@ #1) == 0, (x @@ #1)^2 == #2] &, {pat[nm], tg}]], Flatten[o], WorkingPrecision -> WP];
sig[s_] := Module[{Q = o /. s}, Sort[Round[10^4 Abs[Flatten[Table[2 Q[[a, j]] Q[[b, j]], {j, 3}, {a, 1, 2}, {b, a + 1, 3}]]]]]];
fixmu[A_] := Module[{a = A[[1, 1]], c = A[[2, 1]], d = A[[2, 2]], tt, disc, l1, l2}, tt = a + d; disc = Sqrt[tt^2 - 4]; l1 = (tt + disc)/2; l2 = (tt - disc)/2; If[Abs[l1] < Abs[l2], {l1, l2} = {l2, l1}]; {(l1 - d)/c, (l2 - d)/c, Abs[l2/l1]}];
diskset[A_, G_] := Module[{pp, pm, mu, out = {}}, {pp, pm, mu} = fixmu[A];
  Do[With[{rho = Exp[Log[mu] (1 - k/G)]}, Module[{R = rho/mu (1 - 10^-9), c1, r1, c2, r2, tt}, c1 = (pp - rho^2 pm)/(1 - rho^2); r1 = rho Abs[pp - pm]/Abs[1 - rho^2]; tt = 1/R; c2 = (pm - tt^2 pp)/(1 - tt^2); r2 = tt Abs[pp - pm]/Abs[1 - tt^2];
      If[Abs[c1 - c2] > (r1 + r2) (1 + 10^-6), AppendTo[out, {c1, r1, c2, r2}]]]], {k, 1, G - 1}]; out];
okd[DA_, DB_] := AnyTrue[Tuples[{DA, DB}], Function[p, With[{a = p[[1]], b = p[[2]], m = 1 + 10^-6}, Abs[a[[1]] - b[[1]]] > (a[[2]] + b[[2]]) m && Abs[a[[1]] - b[[3]]] > (a[[2]] + b[[4]]) m && Abs[a[[3]] - b[[1]]] > (a[[4]] + b[[2]]) m && Abs[a[[3]] - b[[3]]] > (a[[4]] + b[[4]]) m]]];
loxT[t_] := ! (Abs[Im[t]] < 10^-9 && -1 - 10^-9 <= Re[t] <= 3 + 10^-9);   (* SO(3) trace t is loxodromic iff t notin [-1,3] *)
pairfree[tg_, th_, tgh_, tghi_, trials_, G_] := Module[{xx = Sqrt[tg + 1], yy = Sqrt[th + 1], zz, ze, A, B, ok = False},
  If[Abs[xx yy] < 10^-8, Return[False]];
  zz = (xx yy + ((tgh + 1) - (tghi + 1))/(xx yy))/2;
  If[Abs[zz^2 - (tgh + 1)] > 10^-8, Return[False]];
  ze = (zz + Sqrt[zz^2 - 4])/2;
  A = {{xx, -1}, {1, 0}}; B = {{0, ze}, {-1/ze, yy}};
  SeedRandom[5];
  Do[If[! ok, Module[{P = RandomComplex[{-1 - I, 1 + I}, {2, 2}], Pi, A2, B2, dA, dB}, P = P/Sqrt[Det[P]]; Pi = Inverse[P]; A2 = P.A.Pi; B2 = P.B.Pi;
      If[Abs[A2[[2, 1]]] > 10^-10 && Abs[B2[[2, 1]]] > 10^-10, dA = diskset[A2, G]; dB = diskset[B2, G]; If[dA =!= {} && dB =!= {} && okd[dA, dB], ok = True]]]], {trials}];
  ok];
trconj[{nm_, tg_, sg_}, cx_, L_, maxtot_, npair_] := Module[{s, Q, Gm, num, words, rec, al, tf, th, mp, P, roots, r0, res = {}, H1, H2},
  s = SelectFirst[solve[nm, tg], If[cx, Max[Abs[Im[Flatten[o /. #]]]] > 10^-100, Max[Abs[Im[Flatten[o /. #]]]] < 10^-TH] && sig[#] == sg &];
  If[MissingQ[s], Return[{nm, tg, "nosol"}]];
  Q = o /. s;
  Gm = <|"a" -> DiagonalMatrix[{1, -1, -1}], "b" -> DiagonalMatrix[{-1, 1, -1}], "c" -> DiagonalMatrix[{-1, -1, 1}], "x" -> 2 Outer[Times, Q[[All, 1]], Q[[All, 1]]] - IdentityMatrix[3], "y" -> 2 Outer[Times, Q[[All, 2]], Q[[All, 2]]] - IdentityMatrix[3], "z" -> 2 Outer[Times, Q[[All, 3]], Q[[All, 3]]] - IdentityMatrix[3]|>;
  num[w_] := Fold[Dot, IdentityMatrix[3], Gm /@ Characters[w]];
  H1 = {"a", "b", "c"}; H2 = {"x", "y", "z"}; words = {};
  rec[w_, last_, ln_] := (If[ln > 0, AppendTo[words, w]]; If[ln < L, Do[If[gi =!= last, Do[rec[w <> g, gi, ln + 1], {g, {H1, H2}[[gi]]}]], {gi, 2}]]);
  rec["", 0, 0];
  al = RootApproximant[Tr[num[#]], 16] & /@ words;
  If[Max[Abs[N[al, TH + 20] - (Tr[num[#]] & /@ words)]] > 10^-TH, Return[{nm, tg, "trfail"}]];
  tf = ToNumberField[al];
  th = FirstCase[tf, AlgebraicNumber[g_, _] :> g, None, Infinity];
  If[th === None, Return[{nm, tg, "rational traces"}]];
  mp = MinimalPolynomial[th, t];
  P = Association[Thread[words -> Map[If[Head[#] === AlgebraicNumber, #[[2]] . t^Range[0, Length[#[[2]]] - 1], #] &, tf]]];
  r0 = N[th, 50];
  roots = t /. NSolve[mp == 0, t, WorkingPrecision -> 50];
  roots = Select[roots, Im[#] >= -10^-30 &];
  Do[Module[{tr, lw, pairs, best = None, cnt = 0},
     tr = Association[Table[w -> N[P[w] /. t -> r], {w, words}]];
     lw = SortBy[Select[words, loxT[tr[#]] &], StringLength];
     pairs = SortBy[Select[Subsets[lw, {2}], StringLength[#[[1]]] + StringLength[#[[2]]] <= maxtot &], StringLength[#[[1]]] + StringLength[#[[2]]] &];
     Do[If[best === None && cnt < npair, cnt++;
       Module[{g = pr[[1]], h = pr[[2]], a3, b3, an, ok},
        a3 = RootApproximant[Tr[num[g <> h]], 16]; b3 = RootApproximant[Tr[num[g <> StringReverse[h]]], 16];
        an = Quiet[ToNumberField[{a3, b3}, th]];
        If[FreeQ[an, ToNumberField] && Abs[N[a3, 100] - Tr[num[g <> h]]] < 10^-90 && Abs[N[b3, 100] - Tr[num[g <> StringReverse[h]]]] < 10^-90,
         an = Map[If[Head[#] === AlgebraicNumber, #[[2]] . t^Range[0, Length[#[[2]]] - 1], #] &, an];
         If[pairfree[tr[g], tr[h], N[an[[1]] /. t -> r], N[an[[2]] /. t -> r], 6, 16], best = {StringLength[g] + StringLength[h], g, h}]]]], {pr, pairs}];
     AppendTo[res, {N[r, 4], Length[lw], cnt, best}]], {r, roots}];
  {nm, Round[10^4 N[tg]], Exponent[mp, t], res}];
