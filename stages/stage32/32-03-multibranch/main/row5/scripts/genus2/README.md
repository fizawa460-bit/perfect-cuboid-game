# genus2/: 種数2 の脚の補空間の楕円曲線（ROW5-ELLIPTIC-FACTOR.md §9）

- `periods.py`・`paths.py`: 種数2 の曲線の周期（折れ線の上の数値積分）、ω₁ の周期の核、補空間の格子の比が Q(i)（など）に入るかの判定。
- `refine.py`: 脚の方程式（二重点の条件）を long double の Newton で解き直す。
- `run6.py GLOB`: `mono6.py` 形式の pickle（共有フォルダ `.task-notes/<スレッド>/genus2/`、`nprime6/covers6/`）の対象の脚を全部判定。
- `controls.py`: 対照（y²=x⁶−1 と次数2の脚）。
- `profs.py n`（`speedup-20261118` の中で実行）・`hur_s1.py`: 対象の形と Hurwitz 数。
- 脚の生成は `MB104/route-E/slack0/speedup-20261118/mono.py` と `nprime6` の `mono6.py`（`mono6.py n 形 empty.pkl outdir seed 秒`、空の分解可能リストで）。
