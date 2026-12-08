# E48 スクリプト（未監査）
- canon5.py n: 被覆一覧（e47/near13/build2.py）から χ0 奇点 2 個の脚を標準形 x·N²/D²（N, D モニック）にする → canon{n}.pkl
- refine.py n DPS: 二重根も未知数にした Newton で DPS 桁へ精密化 → hp{n}_{DPS}.pkl（大きいので保存していない、数分で再生成）
- prodpoly2.py n DPS p widx 型: 型ごとに ∏(T − n₀) を作りガウス有理数で読み、Q(i) 上で因数分解して p の上の分岐指数（nfinit）を出す
- prodpoly4.py: 同じだが多項式を polys/ に保存（分岐判定は使わない。ニュートン多角形の判定は分岐を見落とすので不採用）
- ram_padic.py poly p prec: Q(i) 上の各因子を 5 進で分解し、各因子の分岐指数を読む（大きい型用）
- canon7.py・build7.py: 次数 7 用（読み込みが終わらず未使用）
- ログ: logs/、読んだ多項式: polys/
