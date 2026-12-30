(* conjth: Galois-conjugate embeddings without ToNumberField (for degree-32 fields).
   The set of entry tuples of all solutions of the system with tg and with tg(sqrt5 -> -sqrt5) is Galois-stable.
   theta = fixed rational combination of the entries. If prod (z - theta(t)) over the distinct tuples is irreducible over Q
   and the theta values are distinct, then every tuple is sigma(s) for some embedding sigma (all are conjugates of s).
   Output (as galcx.wl conjs): one line per tuple with Im theta >= 0, or REAL. *)
WP = 600;
c5 = (3 + Sqrt[5])/8; c5b = (3 - Sqrt[5])/8;
o = Array[x, {3, 3}];
pat["L"] = {{1,1},{1,2},{2,1}}; pat["split"] = {{1,1},{1,2},{2,3}}; pat["diag"] = {{1,1},{2,2},{3,3}};
solve[nm_, tg_] := NSolve[Join[Flatten[Table[(Transpose[o].o)[[i, j]] == IdentityMatrix[3][[i, j]], {i, 3}, {j, i, 3}]], MapThread[If[#2 === 0, (x @@ #1) == 0, (x @@ #1)^2 == #2] &, {pat[nm], tg}]], Flatten[o], WorkingPrecision -> WP];
sig[s_] := Module[{Q = o /. s}, Sort[Round[10^4 Abs[Flatten[Table[2 Q[[a, j]] Q[[b, j]], {j, 3}, {a, 1, 2}, {b, a + 1, 3}]]]]]];
uofR[R_] := Module[{P = (R + IdentityMatrix[3])/2, a, ua}, a = First[Ordering[-Abs[Diagonal[P]], 1]]; ua = Sqrt[P[[a, a]]]; P[[a]]/ua];
entOf[s_] := Module[{Q = o /. s}, Flatten[Table[2 Q[[a, j]] Q[[b, j]] - KroneckerDelta[a, b], {j, 3}, {a, 3}, {b, 3}]]];
thOf[e_] := e[[2]] + 2 e[[3]] + 3 e[[5]] + 5 e[[6]] + 7 e[[11]] + 11 e[[15]];
line[m_] := StringRiffle[ToString[NumberForm[N[#], 12, ExponentFunction -> (Null &)]] & /@ Flatten[{Re[#], Im[#]} & /@ Flatten[uofR /@ Partition[Partition[m, 3], 3]]], " "];
conjth[{nm_, tg_, sg_}] := Module[{sols, s, e0, tups, ths, cl, rc, fl, sel},
  sols = Join[solve[nm, tg], If[FreeQ[tg, Sqrt[5]], {}, solve[nm, tg /. Sqrt[5] -> -Sqrt[5]]]];
  s = SelectFirst[sols, Max[Abs[Im[Flatten[o /. #]]]] > 10^-100 && sig[#] == sg &];
  If[MissingQ[s], Return["# nosol"]];
  e0 = entOf[s];
  tups = DeleteDuplicatesBy[entOf /@ sols, Round[10^12 N[#, 30]] &];
  ths = thOf /@ tups;
  If[Min[Abs[Subtract @@@ Subsets[ths, {2}]]] < 10^-50, Return["# theta not separating"]];
  cl = CoefficientList[Expand[Times @@ (z - ths)], z]; rc = Rationalize[Re[cl], 10^-300];
  If[Max[Abs[cl - rc]] > 10^-250, Return["# not rational"]];
  fl = FactorList[rc . z^Range[0, Length[rc] - 1]];
  If[Count[fl, {p_, _} /; Exponent[p, z] > 0] != 1 || fl[[-1, 2]] != 1, Return["# reducible " <> ToString[Exponent[#[[1]], z] & /@ fl]]];
  sel = Select[tups, Im[thOf[#]] >= -10^-50 &];
  StringRiffle[Prepend[If[Max[Abs[Im[#]]] < 10^-40, "REAL", line[#]] & /@ sel, "# " <> nm <> " " <> ToString[Round[10^4 N[tg]]] <> " deg" <> ToString[Length[tups]]], "\n"]];

(* conjthF: same, but keeps only the irreducible factor of prod(z - theta) that vanishes at theta(s) (its roots are exactly the conjugates of s);
   cx = True: s is the non-real solution with signature sg; cx = False: s is the real one. Only non-real conjugates are written. *)
conjthF[{nm_, tg_, sg_}, cx_] := Module[{sols, s, th0, tups, ths, cl, rc, fl, f0, sel, ok},
  sols = Join[solve[nm, tg], If[FreeQ[tg, Sqrt[5]], {}, solve[nm, tg /. Sqrt[5] -> -Sqrt[5]]]];
  s = SelectFirst[sols, If[cx, Max[Abs[Im[Flatten[o /. #]]]] > 10^-100, Max[Abs[Im[Flatten[o /. #]]]] < 10^-200] && sig[#] == sg &];
  If[MissingQ[s], Return["# nosol"]];
  th0 = thOf[entOf[s]];
  tups = DeleteDuplicatesBy[entOf /@ sols, Round[10^12 N[#, 30]] &];
  ths = thOf /@ tups;
  If[Min[Abs[Subtract @@@ Subsets[ths, {2}]]] < 10^-50, Return["# theta not separating"]];
  cl = CoefficientList[Expand[Times @@ (z - ths)], z]; rc = Rationalize[Re[cl], 10^-300];
  If[Max[Abs[cl - rc]] > 10^-250, Return["# not rational"]];
  fl = Select[FactorList[rc . z^Range[0, Length[rc] - 1]][[All, 1]], Exponent[#, z] > 0 &];
  ok[f_, v_] := Abs[f /. z -> v] < 10^-200 Max[1, Abs[v]]^Exponent[f, z] Max[Abs[CoefficientList[f, z]]];
  f0 = SelectFirst[fl, ok[#, th0] &];
  If[MissingQ[f0], Return["# nofactor"]];
  sel = Select[tups, ok[f0, thOf[#]] &];
  If[Length[sel] != Exponent[f0, z], Return["# count mismatch"]];
  sel = Select[sel, Im[thOf[#]] >= -10^-50 && Max[Abs[Im[#]]] > 10^-40 &];
  StringRiffle[Prepend[line /@ sel, "# " <> nm <> " " <> ToString[Round[10^4 N[tg]]] <> " " <> ToString[sg[[1 ;; 3]]] <> " deg" <> ToString[Exponent[f0, z]]], "\n"]];
