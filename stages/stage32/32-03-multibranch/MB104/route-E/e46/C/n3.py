import cypari2; P=cypari2.Pari(); P.allocatemem(2*10**9)
gp=P
# p = k t^2 (t-a)/(t-1); double pts over 0,inf,1,-1
gp('N=k*t^2*(t-a); D=(t-1);')
gp('d1=poldisc(N-D,t); d2=poldisc(N+D,t);')
r=gp('R=polresultant(d1,d2,a)')
print(gp('factor(R)'))
