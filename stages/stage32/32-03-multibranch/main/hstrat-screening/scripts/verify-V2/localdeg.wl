(* V2: independent local factor degrees.  A = O_K/pO_K (O_K from NumberFieldIntegralBasis of a root of the
   monic transform g of the quotient polynomial).  ker(Frob-1) = F_p-span of primitive idempotents;
   for each primitive idempotent e: dim_Fp(A e) = e_i f_i (= degree of the Q_p-factor), rank(Frob^8 on A e) = f_i. *)
localDeg[f_, plist_] := Module[{n, a, ib, M, Minv, pol, coordsOf, tab, res, t0},
  n = Exponent[f, x];
  a = Root[Evaluate[f /. x -> #] &, 1];
  t0 = AbsoluteTime[];
  ib = NumberFieldIntegralBasis[a];
  M = If[Head[#] === AlgebraicNumber, PadRight[#[[2]], n], PadRight[{#}, n]] & /@ ib;
  Minv = Inverse[M];
  pol = Table[M[[i]] . x^Range[0, n - 1], {i, n}];
  coordsOf[q_] := Module[{r = PolynomialRemainder[q, f, x]}, CoefficientList[r, x, n] . Minv];
  tab = Table[coordsOf[pol[[i]] pol[[j]]], {i, n}, {j, n}];
  If[! AllTrue[Flatten[tab], IntegerQ], Return["nonintegral table"]];
  res = Table[Module[{T, mulMat, powMat, F, ker, idem, all, prim, out},
     T = Mod[tab, p];
     mulMat[v_] := Mod[Transpose[Table[v . T[[All, j]], {j, n}]], p];
     powMat[v_, e_] := Module[{r = v}, Do[r = Mod[mulMat[r] . v, p], {e - 1}]; r];
     F = Transpose[Table[powMat[UnitVector[n, i], p], {i, n}]];
     ker = NullSpace[Mod[F - IdentityMatrix[n], p], Modulus -> p];
     all = DeleteCases[Union[Mod[#, p] & /@ (Tuples[Range[0, p - 1], Length[ker]] . ker)], ConstantArray[0, n]];
     idem = Select[all, Mod[mulMat[#] . # - #, p] == ConstantArray[0, n] &];
     prim = Select[idem, Function[e, Count[idem, e2_ /; e2 =!= e && Mod[mulMat[e] . e2, p] == e2] == 0]];
     out = Table[Module[{Le = mulMat[e], dimAe, Fk, fi},
         dimAe = MatrixRank[Le, Modulus -> p];
         Fk = Nest[Mod[F . #, p] &, IdentityMatrix[n], 8];
         fi = MatrixRank[Mod[Fk . Le, p], Modulus -> p];
         {dimAe, fi, dimAe/fi}], {e, prim}];
     {p, Length[prim], SortBy[out, First]}], {p, plist}];
  {Round[AbsoluteTime[] - t0], res}];
