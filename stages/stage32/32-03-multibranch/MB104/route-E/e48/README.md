# E48 スクリプト（未監査）
- canon5.py n: 被覆一覧（e47/near13/build2.py）から χ0 奇点 2 個の脚を標準形 x·N²/D²（N, D モニック）にする → canon{n}.pkl
- refine.py n DPS: 二重根も未知数にした Newton で DPS 桁へ精密化 → hp{n}_{DPS}.pkl（大きいので保存していない、数分で再生成）
- prodpoly2.py n DPS p widx 型: 型ごとに ∏(T − n₀) を作りガウス有理数で読み、Q(i) 上で因数分解して p の上の分岐指数（nfinit）を出す
- prodpoly4.py: 同じだが多項式を polys/ に保存（分岐判定は使わない。ニュートン多角形の判定は分岐を見落とすので不採用）
- ram_padic.py poly p prec: Q(i) 上の各因子を 5 進で分解し、各因子の分岐指数を読む（大きい型用）
- canon7.py・build7.py: 次数 7 用（読み込みが終わらず未使用）
- ログ: logs/、読んだ多項式: polys/
- deg7/（2026-12-09、次数 7 の予想 U_7 の確認）: refine7p.py（被覆の高精度化、途中保存から再開可）・refine7q.py（CRIT で臨界点から出発）→ conv1.py → pp7d.py（分母 2,3,5,7 で S 倍して丸め、積は二分木）→ mlite.py（簡易 Montes で 7 の上の分岐）・qfac.py/irr2.py（軌道の分け方）・hfac.py（ℓ 進の持ち上げで因子を取り出し、厳密な除算で確認）。大きい多項式は共有フォルダ deg7poly/。gmpy2 を入れた mpmath で動かすこと（約50倍速）。
