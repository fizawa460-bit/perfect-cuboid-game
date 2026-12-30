# 独立監査: 草稿PR #1995（W-W の例外の次数）その3: 行5 の r = 2〜4 と残りの手の議論（2026-12-30、Claude）

対象: `reductions/ww-exceptions/ROW5-R2-R4.md`、`R6PLUS.md` §1.1、`LEAF-SMALL-P.md` §4 の一部。その1・その2 は `AUDIT-WW-1995-PART1.md`・`PART2.md`。
**全次数で閉じた行: 6行中1行のまま。**

## 結論
| 項目 | 判定 |
|---|---|
| 行5 を行6 の道具で扱ってよい理由（N ∈ V4、メビウス型の共有点のずれ、補題A、葉の補題、Ω の置き方の包含） | **PASS**（どれも Ω の数とラベルの位置しか使わない） |
| 行5 の p = 13 のたすき掛けの葉 77件（26・24 < 34） | **PASS**、`crossleaf.py` 再実行で一致 |
| 行5 の deg ζ = 1（`deg1_row5.py`、r = 2・3・4） | **再実行で一致**。R⁰ に Ω があると R⁰ の二重点が ⌊(deg R⁰ − 1)/2⌋ 以下になる偶奇の議論を確認 |
| 行5 の deg ζ ≥ 2（`filled5.py`、r = 2・3・4） | **再実行で一致**（下の注: 入力の作り方が書かれていない） |
| `R6PLUS.md` §1.1（共有しない脇の欠け ≥ 4 − deg、行5・6 では脇は全部共有） | **PASS** |
| `LEAF-SMALL-P.md` §4 | **一部 PASS**（6型のうち2型を確認、残り4型は未確認） |

## 1. 確認した中身
- **§1.1.** 共有しない脚1 の脇 Y（次数 e、ζ 側の局所次数 e₀）で、ζ 側以外の分岐しない B̄ の方向は 2e + 2 + e₀。凸包でない方向では脚2 は1つの部屋の値 v の円板にしか行かないので、一致は v のラベルの方向（2e 以下）で各1個まで（補題N で脚1 の部屋は単純な点1個まで）。凸包の方向（deg − 1 個）を除いて、欠け ≥ 3 + e₀ − deg ≥ 4 − deg。行5・6（欠けの予算2）では Y が葉でも、Y の先に脚2 の葉があっても矛盾。**確認した。**
- **`LEAF-SMALL-P.md` §4 の2型.**
  - 行6 (2,1)/(3)（A = (1,3)）: 脚2 の (3) の分岐しない外の B̄ の方向は 2·3 + 2 + a ≥ 9、脚1 はメビウスで一致は6まで、脚2 の欠け ≥ 3 > 2。全部の p で矛盾。
  - 行3・4 (2,1)/(2,1)（u2:Y1 が共有しない葉）: u2 に脚2 の欠け3個が全部入り、A = (1,2) では脚2 の分岐しない方向 ≥ 7 に対し一致 ≤ 6 で欠けが1つ要る。矛盾。

## 2. 再実行（`audit-1995-logs/r5/`）
```
cd fork_row5
python3 -I deg1_row5.py survive_out_row6_2.log 2 13,19,23            → deg1_r2.log と同一
python3 -I deg1_row5.py survive_out_row6_3.log 3 7,13,19,23,31,37,43 → deg1_r3.log と同一
python3 -I deg1_row5.py survive_row6_4.log 4 23,31,47,53             → deg1_r4.log と同一
python3 -I ../fork2_row5n10/shapes.py survive_out_row6_2.log sym     （先に .shapes.pkl を作る。3つとも）
RR=2 python3 -I filled5.py survive_out_row6_2.log row5 1             → filled5_r2.log と同一
RR=3 python3 -I filled5.py survive_out_row6_3.log row5 1             → filled5_r3.log と同一
RR=4 python3 -I filled5.py survive_row6_4.log row5 2                 → filled5_r4.log と同一
python3 -I crossleaf.py leafN_row6_3.log 7,13 3                      → crossleaf_r3.log と同一
```

## 3. 気づいた点（結論に影響しない）
- `ROW5-R2-R4.md` の再現の手順に、`filled5.py` が読む `*.shapes.pkl` の作り方（`shapes.py <log> sym`）が無い。足すとよい。

## #1995 の監査で残っているもの（その1〜3 のまとめ）
- `LEAF-SMALL-P.md` §4 の残り4型（場合分けが長い）と §2 の72件のラベルの議論（補題V）。
- `N6-N8-N9-PROOF.md` §3 の変わり種の場合分け（β̄ が T_N の外の場合と、M が変わり種の場合）と §4 の「Z₂ が中心」の手の議論。
- `R5-ROWS2346.md` §1 の葉でない5型（(H″) の下限は使う型で成り立つことだけ確認、その2 §8）。
- `ROW346-N10-N16-MM.md` の T3 と deg ζ = 2 の2型の手の議論、(C)・(I) の証明。
