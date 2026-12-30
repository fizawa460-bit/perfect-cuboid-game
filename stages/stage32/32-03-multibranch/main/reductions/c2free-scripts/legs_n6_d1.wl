(* The 4 legs of the n=6 layer t=(0,2,0,3,2,3): f = h o g, h(y) = (I y^2 - 1)/(1 - y^2) (branched at -1, -i),
   g of degree 3 with simple critical values 1, -1, s, -s (s^2 = (1-I)/2), normalized: double point over 1 at x=0,
   over -1 at x=inf, over s at x=1.  Prints the odd points of f with labels 0 (over 0, inf), 1 (over 1), 2 (over i),
   which is pts_n6_d1.txt (the layer has no odd points over -1, -i). *)
s = Sqrt[(1 - I)/2];
Q = x^3 - (w/2) x^2 + (r1/2) x + r0/2;
g = 1 + x^2 (-2 x + w)/Q;
eq1 = Numerator[Together[g - s]] /. x -> 1;
eq2 = Numerator[Together[D[g, x]]] /. x -> 1;
eq3 = Discriminant[Numerator[Together[g + s]], x];
sol = NSolve[{eq1 == 0, eq2 == 0, eq3 == 0}, {w, r1, r0}, WorkingPrecision -> 80];
good = Select[sol, Abs[(Q /. #) /. x -> 0] > 10^-30 && Abs[Resultant[Numerator[Together[g - 1]] /. #, Q /. #, x]] > 10^-30 &];
rootsOf[p_] := x /. NSolve[p == 0, x, WorkingPrecision -> 70];
simple[p_] := Module[{r = rootsOf[p]}, Select[r, Count[r, z_ /; Abs[z - #] < 10^-20] == 1 &]];
legpts[sl_] := Module[{G = Together[g /. sl], num, den},
   num = Numerator[G]; den = Denominator[G];
   Join[{0, #} & /@ Join[rootsOf[num - Sqrt[-I] den], rootsOf[num + Sqrt[-I] den]],
    {0, #} & /@ Join[simple[num - den], simple[num + den]],
    {1, #} & /@ Join[rootsOf[num - Sqrt[1 - I] den], rootsOf[num + Sqrt[1 - I] den]],
    {2, #} & /@ Join[simple[num - s den], simple[num + s den]]]];
data = legpts /@ good;
StringRiffle[Flatten[Table[StringJoin[ToString[k], " ", ToString[p[[1]]], " ", ToString[CForm[N[Re[p[[2]]], 25]]], " ", ToString[CForm[N[Im[p[[2]]], 25]]]], {k, 4}, {p, data[[k]]}]], "\n"]
