# K* は D <= artanh(1/sqrt3) で必ず破れること（数値の確認）と、正八面体の頂点を含まない最大の球帽の半径 = arccos(1/sqrt3)
import numpy as np, sys
sys.path.insert(0,'/tmp/gg2/fork_pingpong')
from kstar import kstar, random_t, Bmat, dist_o
rng=np.random.default_rng(11); Dc=np.arctanh(1/np.sqrt(3)); hit=0; n=0; mn=9
for _ in range(300000):
    t=random_t(rng.uniform(0.01,3),rng); D=dist_o(Bmat(t))
    if kstar(t)[0]:
        mn=min(mn,D)
        if D<=Dc: hit+=1
    n+=1
print("K* が成り立った b の D の最小値", mn, " しきい値 artanh(1/√3) =", Dc, " しきい値以下で成り立った数", hit, "/", n)
# 最大の空の球帽: 面の中心方向 (1,1,1)/√3 から頂点までの角
print("面の外接円の角半径 arccos(1/√3) =", np.degrees(np.arccos(1/np.sqrt(3))), "度")
