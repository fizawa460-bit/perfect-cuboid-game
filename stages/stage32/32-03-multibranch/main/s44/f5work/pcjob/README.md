# 自宅PC用の検証ジョブ（面5つ・主張1・組分け 4巡目の重み）

- 中身: `d5.pkl`（面5つの始まり・終わりの事象）、`groups_rat7.pkl`（36組の重み）、`prove.c`（厳密な有理数の分枝限定）、生成スクリプト。
- 準備: `gcc -O2 -o prove prove.c`（Windows は WSL か MSYS2 の gcc。`__int128` を使うので MSVC は不可）。Python 3（標準ライブラリだけ）。
- 実行例（WSL）: `python3 runpc.py groups_rat7.pkl 12 3600 1000 1001 1004 ...`（組番号を省くと36組全部）
- 結果: `out/summary.txt` と、失敗した偶奇ごとの `out/*.err`。この2つをクラウド側に渡す。
