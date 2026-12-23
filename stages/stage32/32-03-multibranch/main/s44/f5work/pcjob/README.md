# 自宅PC用の検証ジョブ（面5つ・主張1・組分け 4巡目の重み）

- 中身: `d5.pkl`（面5つの始まり・終わりの事象）、`groups_rat7.pkl`（36組の重み）、`prove.c`（厳密な有理数の分枝限定）、生成スクリプト。
- 準備: `gcc -O2 -o prove prove.c`（Windows は WSL か MSYS2 の gcc。`__int128` を使うので MSVC は不可）。Python 3（標準ライブラリだけ）。
- 実行例（WSL）: `python3 runpc.py groups_rat7.pkl 12 3600 1000 1001 1004 ...`（組番号を省くと36組全部）
- 結果: `out/summary.txt` と、失敗した偶奇ごとの `out/*.err`。この2つをクラウド側に渡す。

## 主張2 の (B)（1次元の部分）の検証ジョブ

- 内容: 軸の点 Q と、Q に送られる壁の点の部分集合 T ごとに、「Q の Δ（2次元の事象を除く）＋ T の各点の Δ（同）≥ 0」を厳密に検証する。
  2次元の始まりは正なので落とし、2次元の終わりは壁の上にしかなく (A) の側で扱う。全部の T で成り立てば「Q の Δ ＋ 負の壁の点の Δ の和 ≥ 0」の1次元の部分になる。
- 実行例: `python3 runB_pc.py s 12 7200 ./prove2` と `python3 runB_pc.py t 12 7200 ./prove2`（s 軸側 320 問、t 軸側も同程度）
- 結果: `outB_s/summaryB.txt`、`outB_t/summaryB.txt` と失敗した問の `.err`。
