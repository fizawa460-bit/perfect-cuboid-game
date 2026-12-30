(* Complex ping-pong at every complex embedding of the field of the generators (Galois conjugates), GGS-RIGID-SMALL 6.3 *)
WP = 300; TH = 200;
c5 = (3 + Sqrt[5])/8; c5b = (3 - Sqrt[5])/8;
o = Array[x, {3, 3}];
pat["L"] = {{1,1},{1,2},{2,1}}; pat["split"] = {{1,1},{1,2},{2,3}}; pat["diag"] = {{1,1},{2,2},{3,3}};
solve[nm_, tg_] := NSolve[Join[Flatten[Table[(Transpose[o].o)[[i, j]] == IdentityMatrix[3][[i, j]], {i, 3}, {j, i, 3}]], MapThread[If[#2 === 0, (x @@ #1) == 0, (x @@ #1)^2 == #2] &, {pat[nm], tg}]], Flatten[o], WorkingPrecision -> WP];
sig[s_] := Module[{Q = o /. s}, Sort[Round[10^4 Abs[Flatten[Table[2 Q[[a, j]] Q[[b, j]], {j, 3}, {a, 1, 2}, {b, a + 1, 3}]]]]]];
Mu[u_] := {{I u[[3]], I (u[[1]] - I u[[2]])}, {I (u[[1]] + I u[[2]]), -I u[[3]]}};
uofR[R_] := Module[{P = (R + IdentityMatrix[3])/2, a, ua}, a = First[Ordering[-Abs[Diagonal[P]], 1]]; ua = Sqrt[P[[a, a]]]; P[[a]]/ua];
fixmu[A_] := Module[{a = A[[1, 1]], b = A[[1, 2]], c = A[[2, 1]], d = A[[2, 2]], tt, disc, l1, l2}, tt = a + d; disc = Sqrt[tt^2 - 4]; l1 = (tt + disc)/2; l2 = (tt - disc)/2; If[Abs[l1] < Abs[l2], {l1, l2} = {l2, l1}]; {(l1 - d)/c, (l2 - d)/c, Abs[l2/l1]}];
diskset[A_, G_] := Module[{pp, pm, mu, out = {}}, {pp, pm, mu} = fixmu[A];
  Do[With[{rho = Exp[Log[mu] (1 - k/G)]}, Module[{R = rho/mu (1 - 10^-9), c1, r1, c2, r2, tt}, c1 = (pp - rho^2 pm)/(1 - rho^2); r1 = rho Abs[pp - pm]/Abs[1 - rho^2]; tt = 1/R; c2 = (pm - tt^2 pp)/(1 - tt^2); r2 = tt Abs[pp - pm]/Abs[1 - tt^2];
      If[Abs[c1 - c2] > (r1 + r2) (1 + 10^-6), AppendTo[out, {c1, r1, c2, r2}]]]], {k, 1, G - 1}]; out];
okd[DA_, DB_] := AnyTrue[Tuples[{DA, DB}], Function[p, With[{a = p[[1]], b = p[[2]], m = 1 + 10^-6}, Abs[a[[1]] - b[[1]]] > (a[[2]] + b[[2]]) m && Abs[a[[1]] - b[[3]]] > (a[[2]] + b[[4]]) m && Abs[a[[3]] - b[[1]]] > (a[[4]] + b[[2]]) m && Abs[a[[3]] - b[[3]]] > (a[[4]] + b[[4]]) m]]];
lox[A_] := Module[{tt = Tr[A], disc, l1, l2}, disc = Sqrt[tt^2 - 4]; l1 = (tt + disc)/2; l2 = (tt - disc)/2; Abs[Abs[l1] - Abs[l2]] > 10^-6];
cxsearch[us_, L_, maxtot_, trials_, G_] := Module[{H1, H2, W0, words, rec, best = None, P, Pi, W, found},
  H1 = {{"a", Mu[{1, 0, 0}]}, {"b", Mu[{0, 1, 0}]}, {"c", Mu[{0, 0, 1}]}};
  H2 = {{"x", Mu[us[[1]]]}, {"y", Mu[us[[2]]]}, {"z", Mu[us[[3]]]}};
  words = {};
  rec[w_, last_, mat_, ln_] := (If[ln > 0, AppendTo[words, {w, mat}]]; If[ln < L, Do[If[gi =!= last, Do[rec[w <> g[[1]], gi, mat.g[[2]], ln + 1], {g, {H1, H2}[[gi]]}]], {gi, 2}]]);
  rec["", 0, IdentityMatrix[2], 0];
  W0 = Select[words, lox[#[[2]]] &];
  If[W0 === {}, Return["no loxodromic word"]];
  SeedRandom[11];
  Do[If[best === None,
    P = RandomComplex[{-1 - I, 1 + I}, {2, 2}]; P = P/Sqrt[Det[P]]; Pi = Inverse[P];
    W = Select[{#[[1]], diskset[P.#[[2]].Pi, G]} & /@ Select[W0, Abs[(P.#[[2]].Pi)[[2, 1]]] > 10^-10 &], #[[2]] =!= {} &];
    W = SortBy[W, StringLength[#[[1]]] &];
    found = None;
    Module[{byl = GroupBy[W, StringLength[#[[1]]] &]},
     Do[If[found === None, Do[If[found === None && KeyExistsQ[byl, la] && KeyExistsQ[byl, tot - la],
          Do[If[found === None && wa[[1]] =!= wb[[1]] && okd[wa[[2]], wb[[2]]], found = {tot, wa[[1]], wb[[1]]}], {wa, byl[la]}, {wb, byl[tot - la]}]], {la, 1, Floor[tot/2]}]], {tot, 2, maxtot}]];
    If[found =!= None, best = found]], {trials}];
  best];
galcx[{nm_, tg_, sg_}, cx_, L_, maxtot_, trials_] := Module[{s, Q, ent, alg, an, th, mp, roots, vec, res = {}},
  s = SelectFirst[solve[nm, tg], If[cx, Max[Abs[Im[Flatten[o /. #]]]] > 10^-100, Max[Abs[Im[Flatten[o /. #]]]] < 10^-TH] && sig[#] == sg &];
  If[MissingQ[s], Return[{nm, tg, "nosol"}]];
  Q = o /. s;
  ent = Flatten[Table[2 Q[[a, j]] Q[[b, j]] - KroneckerDelta[a, b], {j, 3}, {a, 3}, {b, 3}]];
  alg = RootApproximant[#, 16] & /@ ent;
  If[Max[Abs[N[alg, TH + 20] - ent]] > 10^-TH, Return[{nm, tg, "fail"}]];
  an = ToNumberField[alg];
  th = FirstCase[an, AlgebraicNumber[g_, _] :> g, None, Infinity];
  mp = MinimalPolynomial[th, t];
  vec = Map[If[Head[#] === AlgebraicNumber, #[[2]] . t^Range[0, Length[#[[2]]] - 1], #] &, an];
  roots = t /. NSolve[mp == 0, t, WorkingPrecision -> 60];
  roots = Select[roots, Im[#] >= 0 &];
  Do[With[{Rs = Partition[Partition[N[vec /. t -> r, 30], 3], 3]},
     Module[{us = uofR /@ Rs, real = Max[Abs[Im[N[vec /. t -> r, 30]]]] < 10^-20},
      AppendTo[res, {N[r, 6], If[real, "real", cxsearch[N[us], L, maxtot, trials, 12]]}]]], {r, roots}];
  {nm, Round[10^4 N[tg]], Exponent[mp, t], res}];

(* conjs: export the u-vectors of every complex Galois-conjugate embedding (one with Im >= 0 per pair) for runconj.py.
   Output: "# name tg" then one line per embedding: 18 reals (Re, Im of u_x, u_y, u_z), or REAL. *)
conjs[{nm_, tg_, sg_}, cx_] := Module[{s, Q, ent, alg, an, th, mp, roots, vec, out = {"# " <> nm <> " " <> ToString[Round[10^4 N[tg]]]}},
  s = SelectFirst[solve[nm, tg], If[cx, Max[Abs[Im[Flatten[o /. #]]]] > 10^-100, Max[Abs[Im[Flatten[o /. #]]]] < 10^-TH] && sig[#] == sg &];
  If[MissingQ[s], Return[{nm, tg, "nosol"}]];
  Q = o /. s;
  ent = Flatten[Table[2 Q[[a, j]] Q[[b, j]] - KroneckerDelta[a, b], {j, 3}, {a, 3}, {b, 3}]];
  alg = RootApproximant[#, 16] & /@ ent;
  If[Max[Abs[N[alg, TH + 20] - ent]] > 10^-TH, Return[{nm, tg, "fail"}]];
  an = ToNumberField[alg];
  th = FirstCase[an, AlgebraicNumber[g_, _] :> g, None, Infinity];
  mp = MinimalPolynomial[th, t];
  vec = Map[If[Head[#] === AlgebraicNumber, #[[2]] . t^Range[0, Length[#[[2]]] - 1], #] &, an];
  roots = Select[t /. NSolve[mp == 0, t, WorkingPrecision -> 60], Im[#] >= 0 &];
  Do[With[{v = N[vec /. t -> r, 30]},
     If[Max[Abs[Im[v]]] < 10^-20, AppendTo[out, "REAL"],
      AppendTo[out, StringRiffle[ToString[CForm[#]] & /@ Flatten[{Re[#], Im[#]} & /@ Flatten[uofR /@ Partition[Partition[v, 3], 3]]], " "]]]], {r, roots}];
  StringRiffle[out, "\n"]];
