(* p-adic tree ping-pong using only traces: v_P(tau) for tau in the trace field, P any prime (see GGS-RIGID-SMALL 6.2) *)
WP = 300; TH = 200;
c5 = (3 + Sqrt[5])/8; c5b = (3 - Sqrt[5])/8;
o = Array[x, {3, 3}];
pat["L"] = {{1,1},{1,2},{2,1}}; pat["split"] = {{1,1},{1,2},{2,3}}; pat["diag"] = {{1,1},{2,2},{3,3}};
solve[nm_, tg_] := NSolve[Join[Flatten[Table[(Transpose[o].o)[[i, j]] == IdentityMatrix[3][[i, j]], {i, 3}, {j, i, 3}]], MapThread[If[#2 === 0, (x @@ #1) == 0, (x @@ #1)^2 == #2] &, {pat[nm], tg}]], Flatten[o], WorkingPrecision -> WP];
sig[s_] := Module[{Q = o /. s}, Sort[Round[10^4 Abs[Flatten[Table[2 Q[[a, j]] Q[[b, j]], {j, 3}, {a, 1, 2}, {b, a + 1, 3}]]]]]];
vq[q_, l_] := If[q === 0, Infinity, IntegerExponent[Numerator[q], l] - IntegerExponent[Denominator[q], l]];
hensel[f_, g0_, h0_, l_, K_] := Module[{g = g0, h = h0, s, tt, e, a, b},
  {s, tt} = PolynomialExtendedGCD[g0, h0, t, Modulus -> l][[2]];
  Do[e = PolynomialMod[Expand[(f - g h)/l^k], l];
   a = PolynomialMod[PolynomialRemainder[Expand[e tt], g, t, Modulus -> l], l];
   b = PolynomialMod[PolynomialRemainder[Expand[e s], h, t, Modulus -> l], l];
   g = Expand[g + l^k a]; h = Expand[h + l^k b], {k, 1, K - 1}]; g];
pvals[th_, l_] := Module[{ib = NumberFieldIntegralBasis[th], dk = NumberFieldDiscriminant[th], eta, e2, mp2, k = 0, ok = False, rr, fl, out = {}, G, H, F},
  If[Length[ib] == 1, Return[{{l, {1, 1}, Function[e, vq[e, l]]}}]];
  While[! ok && k < 60, k++; eta = ToNumberField[RandomInteger[{-3, 3}, Length[ib]] . ib, th]; rr = Quiet[ToNumberField[th, eta]];
   If[Head[rr] === AlgebraicNumber, e2 = rr[[1]]; mp2 = MinimalPolynomial[e2, t];
    ok = Exponent[mp2, t] == Length[ib] && Coefficient[mp2, t, Length[ib]] == 1 && AllTrue[CoefficientList[mp2, t], IntegerQ] && IntegerExponent[Discriminant[mp2, t]/dk, l] == 0]];
  If[! ok, Return[{}]];
  rr = rr[[2]] . t^Range[0, Length[ib] - 1];
  fl = Select[FactorList[mp2, Modulus -> l], Exponent[#[[1]], t] > 0 &];
  Do[G = PolynomialMod[fi[[1]]^fi[[2]], l];
   H = PolynomialMod[PolynomialQuotient[mp2, G, t, Modulus -> l], l];
   F = If[Length[fl] == 1, mp2, hensel[mp2, G, H, l, 60]];
   If[! AllTrue[CoefficientList[PolynomialRemainder[mp2, F, t], t], vq[#, l] >= 55 &], Continue[]];
   With[{FF = F, R = rr, M2 = mp2, ll = l}, AppendTo[out, {l, {Exponent[fi[[1]], t], fi[[2]]}, Function[e, vq[Resultant[FF, PolynomialRemainder[Expand[e /. t -> R], M2, t], t], ll]]}]], {fi, fl}];
  out];
canon[w_] := Module[{n = StringLength[w], rs}, rs = Join[Table[StringRotateLeft[w, k], {k, 0, n - 1}], Table[StringRotateLeft[StringReverse[w], k], {k, 0, n - 1}]]; First[Sort[rs]]];
trcert[{nm_, tg_, sg_}, maxl_, npairs_, cx_] := Module[{s, Q, G, words, fr, nfr, tr, cyc, al, den, hyp, pairs, res = None, tried = 0, num, rec, gn, hn},
  s = SelectFirst[solve[nm, tg], If[cx, Max[Abs[Im[Flatten[o /. #]]]] > 10^-100, Max[Abs[Im[Flatten[o /. #]]]] < 10^-TH] && sig[#] == sg &];
  If[MissingQ[s], Return[{nm, tg, "nosol"}]];
  Q = o /. s;
  G = <|"a" -> DiagonalMatrix[{1, -1, -1}], "b" -> DiagonalMatrix[{-1, 1, -1}], "c" -> DiagonalMatrix[{-1, -1, 1}], "x" -> 2 Outer[Times, Q[[All, 1]], Q[[All, 1]]] - IdentityMatrix[3], "y" -> 2 Outer[Times, Q[[All, 2]], Q[[All, 2]]] - IdentityMatrix[3], "z" -> 2 Outer[Times, Q[[All, 3]], Q[[All, 3]]] - IdentityMatrix[3]|>;
  num[w_] := Fold[Dot, IdentityMatrix[3], G /@ Characters[w]];
  words = {}; fr = {""};
  Do[nfr = {}; Do[Do[If[w === "" || StringTake[w, -1] =!= c, AppendTo[nfr, w <> c]], {c, Keys[G]}], {w, fr}]; fr = nfr; words = Join[words, fr], {maxl}];
  cyc = DeleteDuplicates[canon /@ Select[words, StringLength[#] >= 2 && StringTake[#, 1] =!= StringTake[#, -1] &]];
  rec[z_] := Module[{r = RootApproximant[z, 16]}, If[Abs[N[r, TH + 20] - z] < 10^-TH, r, $Failed]];
  al = Association[Table[w -> rec[Tr[num[w]]], {w, cyc}]];
  den = Association[Table[w -> If[al[w] === $Failed, {}, FactorInteger[Abs[Coefficient[MinimalPolynomial[al[w], t], t, Exponent[MinimalPolynomial[al[w], t], t]]]][[All, 1]] /. {1} -> {}], {w, cyc}]];
  hyp = Select[cyc, den[#] =!= {} &];
  pairs = SortBy[Select[Subsets[hyp, {2}], Intersection[den[#[[1]]], den[#[[2]]]] =!= {} &], StringLength[#[[1]]] + StringLength[#[[2]]] &];
  Do[If[res === None && tried < npairs, tried++;
     Module[{g = pr[[1]], h = pr[[2]], ts, an, th, vec, ok = False},
      ts = {al[g], al[h], rec[Tr[num[g <> h]]], rec[Tr[num[g <> StringReverse[h]]]]};
      If[FreeQ[ts, $Failed],
       an = ToNumberField[ts];
       th = FirstCase[an, AlgebraicNumber[gg_, _] :> gg, None, Infinity];
       vec = If[th === None, ts, Map[If[Head[#] === AlgebraicNumber, #[[2]] . t^Range[0, Length[#[[2]]] - 1], #] &, an]];
       Do[Do[With[{v = vv[[3]]}, Module[{l1, l2, l3, l4},
            {l1, l2, l3, l4} = Max[0, -v[Expand[# - 1]]] & /@ vec;
            If[l1 > 0 && l2 > 0 && Min[l3, l4] > Abs[l1 - l2], res = {StringLength[g] + StringLength[h], g, h, vv[[1]], vv[[2]], {l1, l2, l3, l4}}]]], {vv, If[th === None, {{l, {1, 1}, Function[e, vq[e, l]]}}, pvals[th, l]]}], {l, Intersection[den[g], den[h]]}]]]], {pr, pairs}];
  {nm, Round[10^4 N[tg]], Length[cyc], Length[hyp], tried, res}];
