(* WP = 100, RA = 8, TH = 60 for most configs; WP = 300, RA = 16, TH = 200 for the degree-8 fields *)
WP = 100; RA = 8; TH = 60;
c5 = (3 + Sqrt[5])/8; c5b = (3 - Sqrt[5])/8;
o = Array[x, {3, 3}];
pat["L"] = {{1,1},{1,2},{2,1}}; pat["split"] = {{1,1},{1,2},{2,3}}; pat["diag"] = {{1,1},{2,2},{3,3}};
solve[nm_, tg_] := NSolve[Join[Flatten[Table[(Transpose[o].o)[[i, j]] == IdentityMatrix[3][[i, j]], {i, 3}, {j, i, 3}]], MapThread[If[#2 === 0, (x @@ #1) == 0, (x @@ #1)^2 == #2] &, {pat[nm], tg}]], Flatten[o], WorkingPrecision -> WP];
sig[s_] := Module[{Q = o /. s}, Sort[Round[10^4 Abs[Flatten[Table[2 Q[[a, j]] Q[[b, j]], {j, 3}, {a, 1, 2}, {b, a + 1, 3}]]]]]];
uniq[gen_, l_] := Module[{ib = NumberFieldIntegralBasis[gen], dk = NumberFieldDiscriminant[gen], res = 0, eta, mp, k = 0},
  While[res == 0 && k < 40, k++; eta = ToNumberField[RandomInteger[{-3, 3}, Length[ib]] . ib, gen]; mp = MinimalPolynomial[eta, t];
   If[Exponent[mp, t] == Length[ib] && IntegerExponent[Discriminant[mp, t]/dk, l] == 0, res = Length[Select[FactorList[mp, Modulus -> l], Exponent[#[[1]], t] > 0 &]]]]; res];
vq[q_, l_] := If[q === 0, Infinity, IntegerExponent[Numerator[q], l] - IntegerExponent[Denominator[q], l]];
hensel[f_, g0_, h0_, l_, K_] := Module[{g = g0, h = h0, s, tt, e, a, b},
  {s, tt} = PolynomialExtendedGCD[g0, h0, t, Modulus -> l][[2]];
  Do[e = PolynomialMod[Expand[(f - g h)/l^k], l];
   a = PolynomialMod[PolynomialRemainder[Expand[e tt], g, t, Modulus -> l], l];
   b = PolynomialMod[PolynomialRemainder[Expand[e s], h, t, Modulus -> l], l];
   g = Expand[g + l^k a]; h = Expand[h + l^k b], {k, 1, K - 1}]; g];
pvals[th_, mm_, l_] := Module[{ib = NumberFieldIntegralBasis[th], dk = NumberFieldDiscriminant[th], eta, e2, mp2, k = 0, ok = False, rr, fl, out = {}, G, H, F},
  While[! ok && k < 60, k++; eta = ToNumberField[RandomInteger[{-3, 3}, Length[ib]] . ib, th]; rr = ToNumberField[th, eta];
   If[Head[rr] === AlgebraicNumber, e2 = rr[[1]]; mp2 = MinimalPolynomial[e2, t];
    ok = Exponent[mp2, t] == Length[ib] && Coefficient[mp2, t, Length[ib]] == 1 && AllTrue[CoefficientList[mp2, t], IntegerQ] && IntegerExponent[Discriminant[mp2, t]/dk, l] == 0]];
  If[! ok, Return[{}]];
  rr = rr[[2]] . t^Range[0, Length[ib] - 1];
  If[Abs[N[(rr /. t -> e2) - th, 40]] > 10^-25, Return[{}]];
  fl = Select[FactorList[mp2, Modulus -> l], Exponent[#[[1]], t] > 0 &];
  Do[G = PolynomialMod[fi[[1]]^fi[[2]], l];
   H = PolynomialMod[PolynomialQuotient[mp2, G, t, Modulus -> l], l];
   F = If[Length[fl] == 1, mp2, hensel[mp2, G, H, l, 60]];
   If[! AllTrue[CoefficientList[PolynomialRemainder[mp2, F, t], t], vq[#, l] >= 55 &], Continue[]];
   With[{FF = F, R = rr, M2 = mp2, ll = l}, AppendTo[out, {l, {Exponent[fi[[1]], t], fi[[2]]}, Function[e, vq[Resultant[FF, PolynomialRemainder[Expand[e /. t -> R], M2, t], t], ll]]}]], {fi, fl}];
  out];
prep[{nm_, tg_, sg_}] := Module[{s, Q, ent, alg, d, cands, best = None, mp, mm, vec, an, th, rots, red},
  s = SelectFirst[solve[nm, tg], Max[Abs[Im[Flatten[o /. #]]]] < 10^-TH && sig[#] == sg &];
  If[MissingQ[s], Return["nosol"]];
  Q = o /. s;
  ent = Flatten[Table[2 Q[[a, j]] Q[[b, j]] - KroneckerDelta[a, b], {j, 3}, {a, 3}, {b, 3}]];
  alg = RootApproximant[#, RA] & /@ ent;
  If[Max[Abs[N[alg, TH + 20] - ent]] > 10^-TH, Return["fail"]];
  d = Max[Append[Length[#[[2]]] & /@ Cases[ToNumberField[alg], _AlgebraicNumber], 1]];
  If[d == 1, Return["rational"]];
  cands = Join[DeleteDuplicates[alg], Flatten[Table[alg[[i]] + 2 alg[[j]], {i, 1, 27}, {j, 1, 27}]]];
  Do[If[best === None, mp = MinimalPolynomial[c, t]; If[Exponent[mp, t] == d, best = {c, mp}]], {c, cands}];
  an = ToNumberField[alg, best[[1]]];
  th = First[Cases[an, AlgebraicNumber[g_, _] :> g, Infinity]];
  mp = MinimalPolynomial[th, t]; mm = Expand[mp/Coefficient[mp, t, d]];
  vec = Map[If[Head[#] === AlgebraicNumber, #[[2]], PadRight[{#}, d]] &, an];
  rots = Partition[Partition[(# . t^Range[0, d - 1]) & /@ vec, 3], 3];
  red[e_] := PolynomialRemainder[Expand[e], mm, t];
  If[Max[Abs[N[Flatten[rots /. t -> th], 50] - ent]] > 10^-40, Return["vecfail"]];
  If[Or @@ Flatten[Table[red[(rots[[k]].rots[[k]])[[i, j]] - KroneckerDelta[i, j]] =!= 0, {k, 3}, {i, 3}, {j, 3}]], Return["notinv"]];
  {d, mm, th, rots, Flatten[vec]}];
cert2[it_, maxl_, hmax_, pw_:1] := Module[{p = prep[it], d, mm, th, rots, vec, red, gens, words, fr, nfr, vals = {}, res = {}, tl, hyp, trp, bestc, v, cl, nw, ls},
  If[StringQ[p], Return[{it[[1]], it[[2]], p}]];
  {d, mm, th, rots, vec} = p;
  red[e_] := PolynomialRemainder[Expand[e], mm, t];
  gens = <|"a" -> DiagonalMatrix[{1, -1, -1}], "b" -> DiagonalMatrix[{-1, 1, -1}], "c" -> DiagonalMatrix[{-1, -1, 1}], "x" -> rots[[1]], "y" -> rots[[2]], "z" -> rots[[3]]|>;
  words = <|"" -> IdentityMatrix[3]|>; fr = {""};
  Do[nfr = {}; Do[Do[If[w === "" || StringTake[w, -1] =!= c, words[w <> c] = Map[red, words[w].gens[c], {2}]; AppendTo[nfr, w <> c]], {c, Keys[gens]}], {w, fr}]; fr = nfr, {maxl}];
  ls = Union[{2, 3, 5, 7}, Select[FactorInteger[LCM @@ Denominator[vec]][[All, 1]], # < 200 &]];
  Do[vals = Join[vals, pvals[th, mm, l]], {l, ls}];
  trp[A_, B_] := red[Total[A Transpose[B], 2]];
  Do[v = vv[[3]];
   tl = Association[Table[w -> Max[0, -v[red[Tr[words[w]] - 1]]], {w, Rest[Keys[words]]}]];
   hyp = Take[SortBy[Select[Keys[tl], tl[#] > 0 &], StringLength], UpTo[hmax]];
   If[pw > 1, Do[Do[With[{wk = StringRepeat[w, k]}, If[! KeyExistsQ[words, wk], words[wk] = Map[red, MatrixPower[words[w], k], {2}]]; tl[wk] = k tl[w]; AppendTo[hyp, wk]], {k, 2, pw}], {w, Take[hyp, UpTo[40]]}]];
   bestc = None;
   Do[If[bestc === None || StringLength[g] + StringLength[h] < bestc[[1]],
     If[Max[0, -v[trp[words[g], words[h]] - 1]] > Abs[tl[g] - tl[h]] && Max[0, -v[trp[words[g], Transpose[words[h]]] - 1]] > Abs[tl[g] - tl[h]],
      bestc = {StringLength[g] + StringLength[h], g, h, tl[g], tl[h]}]], {g, hyp}, {h, hyp}];
   If[bestc =!= None, AppendTo[res, {vv[[1]], vv[[2]], bestc}]], {vv, vals}];
  If[res === {},
   cl = <|IdentityMatrix[3] -> 1|>; fr = {IdentityMatrix[3]};
   While[fr =!= {} && Length[cl] <= 400, nfr = {};
    Do[Do[nw = Map[red, m.g, {2}]; If[! KeyExistsQ[cl, nw], cl[nw] = 1; AppendTo[nfr, nw]], {g, Values[gens]}], {m, fr}]; fr = nfr];
   Return[{it[[1]], Round[10^4 N[it[[2]]]], d, CoefficientList[mm, t], {#[[1]], #[[2]]} & /@ vals, "nocert", If[fr === {}, {"finite", Length[cl]}, "closure>400"]}]];
  {it[[1]], Round[10^4 N[it[[2]]]], d, CoefficientList[mm, t], {#[[1]], #[[2]]} & /@ vals, MinimalBy[res, #[[3, 1]] &, 1]}];

(* cert4: same test, primes taken from the denominators only, largest first, stops at the first pair with total length <= 6 (used for the degree-8 fields) *)
cert4[it_, maxl_, hmax_] := Module[{p = prep[it], d, mm, th, rots, vec, red, gens, words, fr, nfr, vals, res = {}, tl, hyp, trp, bestc, v, ls, done = False},
  If[StringQ[p], Return[{it[[1]], it[[2]], p}]];
  {d, mm, th, rots, vec} = p;
  red[e_] := PolynomialRemainder[Expand[e], mm, t];
  gens = <|"a" -> DiagonalMatrix[{1, -1, -1}], "b" -> DiagonalMatrix[{-1, 1, -1}], "c" -> DiagonalMatrix[{-1, -1, 1}], "x" -> rots[[1]], "y" -> rots[[2]], "z" -> rots[[3]]|>;
  words = <|"" -> IdentityMatrix[3]|>; fr = {""};
  Do[nfr = {}; Do[Do[If[w === "" || StringTake[w, -1] =!= c, words[w <> c] = Map[red, words[w].gens[c], {2}]; AppendTo[nfr, w <> c]], {c, Keys[gens]}], {w, fr}]; fr = nfr, {maxl}];
  ls = Reverse[Select[FactorInteger[LCM @@ Denominator[vec]][[All, 1]], # < 200 &]];
  trp[A_, B_] := red[Total[A Transpose[B], 2]];
  Do[If[! done, vals = pvals[th, mm, l];
    Do[v = vv[[3]];
     tl = Association[Table[w -> Max[0, -v[red[Tr[words[w]] - 1]]], {w, Rest[Keys[words]]}]];
     hyp = Take[SortBy[Select[Keys[tl], tl[#] > 0 &], StringLength], UpTo[hmax]];
     bestc = None;
     Do[If[bestc === None || StringLength[g] + StringLength[h] < bestc[[1]],
       If[Max[0, -v[trp[words[g], words[h]] - 1]] > Abs[tl[g] - tl[h]] && Max[0, -v[trp[words[g], Transpose[words[h]]] - 1]] > Abs[tl[g] - tl[h]],
        bestc = {StringLength[g] + StringLength[h], g, h, tl[g], tl[h]}]], {g, hyp}, {h, hyp}];
     If[bestc =!= None, AppendTo[res, {vv[[1]], vv[[2]], bestc}]; If[bestc[[1]] <= 6, done = True]], {vv, vals}]], {l, ls}];
  {it[[1]], Round[10^4 N[it[[2]]]], d, ls, If[res === {}, "nocert", MinimalBy[res, #[[3, 1]] &, 1]]}];
(* usage: L = {{"L", {0, c5b, c5b}, {0,0,561,1816,1816,5317,5590,5590,5878}}, ...} (items.txt); cert2[#, 5, 150] & /@ L
   order-6 leftovers: cert2[#, 6, 300, 3]; degree-8 fields: WP = 300; RA = 16; TH = 200; cert4[#, 4, 80] *)
