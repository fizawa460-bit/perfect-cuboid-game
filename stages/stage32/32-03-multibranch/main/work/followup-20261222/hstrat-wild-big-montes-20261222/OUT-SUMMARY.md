# 大きい2件（Ω756・Ω1456）の ℓ=5 Montes 次段: 本番出力の要約（2026-12-23 回収）

出所: 自宅PCの WSL `/root/montes-big-20261222/hstrat-wild-big-montes-20261222/`（最終更新 2026-12-22 16:39）。
回収時点で動いているプロセスはない（計算は止まっている）。

元の多項式:
- `/root/w3-big-20261222/poly7_112233_omega756.gp`
- `/root/w3-big-20261222/all121233/poly7_121233_omega1456.gp`

`montes_type.py` は、出力 `out-*-type*.txt` を作った新しい版で置き換えた（main にあった版は古い）。
gate-f*.txt は main の版と末尾の改行だけが違うので、入れていない。

## 最終の判定（out-*-type-m5.txt）

π=(2,−1) と π=(2,1) の 2 つで、どちらも同じ判定が出ている。以下は 1 つの π あたり。

### Ω1456（121233）: 全クラスタ判定済み
| クラスタ（delta, m, 大きさ） | 判定 |
|---|---|
| 1, 20, 60 | orbit=5（分離可能な剰余、e_prod=20） |
| 1, 50, 150 | ORBIT>=25（e_prod=50） |
| 1, 50, 150 | ORBIT>=25（e_prod=50） |
| 1, 25, 25 | ORBIT>=25（e_prod=25） |
| 1, 25, 25 | ORBIT>=25（e_prod=25） |
| 1, 125, 125 | ORBIT>=25（e_prod=125） |
| 1, 250, 250 | ORBIT>=25（e_prod=125） |
| 2, 50, 100 | ORBIT>=25（e_prod=25） |

UNDECIDED は 0。

### Ω756（112233）: 1 クラスタが未完
| クラスタ（delta, m, 大きさ） | 判定 |
|---|---|
| 1, 12, 36 | orbit=1（分離可能な剰余、e_prod=4） |
| 1, 50, 150 | ORBIT>=25（e_prod=50） |
| 1, 25, 25 | ORBIT>=25（e_prod=25） |
| 1, 120, 120 | **BRANCH**（剰余が (2,1)・(10,1) に分かれる。lambda_next=3/2、e_prod=10）→ 枝ごとの次段が未実行 |
| 1, 125, 125 | ORBIT>=25（e_prod=25） |

続きは `python3 montes_rec.py <多項式> <ラベル>` で回せる、とのこと（未実行）。

## そのほかの出力
- `out-*-montes.txt`, `out-112233-montes-A60.txt`: 初段（montes_big.py）。多くが UNDECIDED(inseparable residual)。type 版で解消された。
- `out-*-type.txt`: m5 版の前の実行。orbit=1/orbit=5 のクラスタの行がない以外は m5 と同じ判定。
- `out-112233-type-balanced.txt`: `residual_of_segment` の assert で途中終了（AssertionError）。
