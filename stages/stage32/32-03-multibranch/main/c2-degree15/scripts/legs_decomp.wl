(* F_17 の脚 f(y) = y N(y^2) / D(y^2) が分解するか: (P(x)Q(y) - P(y)Q(x))/(x - y) を F_17 上で因数分解し、各因子の (x の次数, y の次数) を出す。
   (2,2) の因子 = 3次の内側の関数がある（f = g∘h, deg h = 3）。(14,14) だけ = F_17 上で分解しない。
   legs は lift_n15_l17_k7_legs.txt の {ラベル, N の係数（低い次数から）, D の係数}。Wolfram の時間制限のため数本ずつ回した。 *)
decomp[l_] := Module[{p, q, f, fs},
  p = y FromDigits[Reverse[l[[2]]], y^2]; q = FromDigits[Reverse[l[[3]]], y^2];
  f = Cancel[Expand[p (q /. y -> x) - (p /. y -> x) q]/(x - y)];
  fs = FactorList[f, Modulus -> 17];
  {l[[1]], Sort[{Exponent[#[[1]], x], Exponent[#[[1]], y]} & /@ Rest[fs]]}];
