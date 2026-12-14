# h⁰=1 containment 8,221件 追加処分 最終会計（2026-12-14）

対象: 次数18、h⁰=1、containment で外された 8,221件（読み監査項目2。
橋なし・M1′ 推論だった分への d16 型追加処分）。設計は `DESIGN.md`。
実行: 井澤PC（2026-12-14、lg段 08:29–11:52 JST、2並列・cap600。
照合サンプル3件一致後に本番）。結果zip:
`results/izawa-h1c-package.zip`（43,371,112バイト、ユーザー受領 14:48 JST）、
展開先 `results/izawa-h1c-package/`。

## lg段（8,221件、四分カウント）

tally.json と `.out` 全件 grep 再計算が完全一致:

| 判定 | 件数 | 扱い |
|---|---|---|
| integral（LG-REMAINDER-INTEGRAL） | 4,554 | Lemma G で閉鎖。剰余 bound 分布 {2:1, 3:1056, 4:65, 5:646, 6:361, 7:924, 8:758, 9:743}、全て ≥2 |
| only-known（LG-ONLY-KNOWN） | 3,651 | Lemma K（d18適応確定済み）で閉鎖 |
| reducible（LG-REMAINDER-REDUCIBLE） | 14 | rr段へ |
| not-a-curve（residual not a curve） | 2 | 下記、Lemma K で閉鎖 |
| 上限到達・エラー・未着手 | 0 | cap.txt / unstarted.txt 空 |

判定確定 8,221／上限だが確定 0／上限・判定なし 0／未着手 0。

## not-a-curve 2件（lg_672481、lg_921056）

どちらも `base locus outside D's curves: dim -1 degree 0`、すなわち
Bp = sat(B, Dc) が単位イデアルで、基点スキーム B の支持が D曲線の和集合に
含まれる。D曲線は既知曲線（label≤92）か例外曲線 E_p（label>92）なので、
M_p の支持は92既知曲線＋48 E_p に含まれ、Lemma K の仮定と一致する。
only-known 経路（Bp から既知曲線を飽和除去して dim<2）より強い形であり、
生成器が `dim(Bp) != 2` で早期終了した分類上の漏れにすぎない。
**Lemma K で閉鎖と数える**（追加計算不要）。

## rr段（reducible 14件、cap1800・2並列）

- GENUS-SUM 6: 13件（rr_669945、670673、670677、671035–671038、
  671041、671042、949486、949608、949627、949654）→ 閉鎖。
  実行時間は各0–4秒。
- **CAP-HIT: 1件（rr_29818）**。lg判定: 剰余 degree 16、p_a 5、
  known removed 0、平面像2因子。rr段は minAssGTZ(Bp)＋成分 genus で、
  他13件が4秒以内なのに対し1800秒上限到達。詰まりは minAssGTZ。
  → 下記個別処分で閉鎖（2026-12-14、自宅PC、ユーザー承認済み）。

## key 29818 個別処分（2026-12-14、自宅PC）

平面像因子による成分 genus 測定（案 (a) の変形、飽和分割は使わない）:
lg ジョブの平面像 Fp（degree 16 = 剰余 degree、tail で照合済み）を
因数分解し、各因子の genus を normal.lib `genus` で測る。因子の重複度が
1 なら、その因子へ写る成分はちょうど1つで写像次数も1（成分次数の和
16 ＝ Σ 重複度×因子次数 の会計から従う）ので、成分の幾何種数 ＝
平面因子の幾何種数である。重複度 ≠ 1 の場合は判定無効として数える
設計にした。

- ゲート: rr 閉鎖済み3件（669945・670673・949486）で同法を実行し、
  全件 因子 8＋8（重複度1）・genus 3＋3・GENUS-SUM 6 で rr 結果と一致。
- 本件 key 29818: 因子 8＋8（重複度1）・genus 3＋3・**GENUS-SUM 6 ≥ 2
  で閉鎖**（7.6秒、nice 10・1並列・cap1800）。
- ジョブ・出力: `results/split_29818.sing` / `.out`（ゲート3件分も同所）。
  自宅PC側は `/root/h1c-29818/`。

## 最終会計

8,221件中 **8,221件全件閉鎖、OPEN 0**（integral 4,554＋only-known
3,651＋not-a-curve 2＋reducible 14〔rr 13＋個別処分 1、いずれも
GENUS-SUM 6〕）。上限到達・判定なし・未着手は最終形で 0。

## 残る判断

1. 項目4（fibre長さ＝Σλ_p の前提）は著者確認待ちのまま
   （`leaf-d18/AUDIT-REPORT-D18.md`）。
2. パッケージ配置・PR承認。
