\\ 003333 conclusion check (2026-12-22, line A next step), run with gp on home PC.
\\ Original coordinate polynomial f(r)=g(r^2) (even, degree 8, roots = O).
\\ Scaling u = 7^4 * r (K-rational, K=Q(i)) gives F(u)=0 below:
\\   F = 343*x^8 - 376672996*x^6 - 38565933630*x^4
\\       - 20913436085108*x^2 - 1
\\ (from h(z)=z^4-7687204*z^3-5509419090*z^2-20913436085108*z-7,
\\  z=7*u^2, F=h(7*x^2)/7; h is g scaled by z=7^9*y.)
\\ P is the minimal polynomial of u+i over Q (resultant), degree 16
\\ irreducible, so Q(u+i)=K(u), degree 8 over K.
\\ F splits completely over that field (nffactor degrees all 1), hence the
\\ splitting field of F over K lies in the stem field K(u) of degree 8.
\\ F is irreducible over K (line-1 record), so Gal_K(F) is transitive on
\\ the 8 roots and |Gal| is a multiple of 8; but |Gal| = splitting degree
\\ <= 8.  Hence |Gal|=8, the action is regular, and its centraliser in
\\ S_8 has order 8 (the group itself), not 2 = |Sigma_O image|.
\\ So for 003333 the W3 conclusion C = Sigma_O image is FALSE, not merely
\\ unproved.  (Premise already fails: Omega=4 imprimitive.)
F=343*x^8-376672996*x^6-38565933630*x^4-20913436085108*x^2-1;
print("F factor over Q(i): ", factor(F, I));
P=polresultant(subst(F,x,a), (y-a)^2+1, a);
print("deg P=", poldegree(P), " irreducible=", polisirreducible(P));
nf0=nfinit(P);
nf=if(type(nf0)=="t_VEC", nf0[1], nf0);
fac=nffactor(nf,F);
print("factor degrees over Q(u+i): ", apply(v->poldegree(v), fac[,1]~));
