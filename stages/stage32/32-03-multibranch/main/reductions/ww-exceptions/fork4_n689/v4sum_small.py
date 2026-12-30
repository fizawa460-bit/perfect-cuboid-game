# V4-sum count numbers for n=6,8,9 crossed configurations (exact integers).
# upper bound on extras: rows5/6 4n-4, rows3/4 4n-2, row2 4n-6 (n = leg-2 degree)
# leaf lower bound at a main on the other leg's side of degree e (inner direction d0):
#   beta in B̄: 4(p+e) - 2m - 10 ; beta not in B̄: 4(p+e) - m - 12   (m <= e)
def leaf(p,e): return min(4*(p+e)-2*e-10, 4*(p+e)-e-12)
def leaf_in(p,e): return 4*(p+e)-2*e-10
def nonleaf2(p,e):  # main with two inner directions (rows3/4 n=9 shape), cost <= 2*(2+2), 6 outward coincidence dirs
    return 4*(p+e)-8-12
print('n=6 rows5/6 cross: lower',2*leaf(5,1),'upper',4*6-4)
print('n=6 rows3/4 cross: lower (beta in B forced)',2*leaf_in(5,1),'upper',4*6-2)
print('n=8 rows5/6 cross: lower',2*leaf(7,1),'upper',4*8-4)
print('n=8 rows3/4 cross: lower',2*leaf(7,1),'upper',4*8-2)
print('n=9 rows5/6 (2)/(2): lower',2*leaf(7,2),'(1,1)/(1,1):',2*leaf(7,1),'upper',4*9-4)
print('n=9 rows3/4 (2)/(2):',2*leaf(7,2),'(1,1)/(1,1):',2*leaf(7,1),'Z1 leaf e=1 + Z2 nonleaf e=2:',leaf(7,1)+nonleaf2(7,2),'upper',4*9-2)
print('n=9 row2 cross (Z1 on e=2, Z2 on e=1):',leaf(7,2)+leaf(7,1),'upper',4*9-6)
