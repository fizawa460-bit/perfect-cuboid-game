# 次数18リーフ 読み監査パッケージ索引（2026-12-13 組み立て）

対象: `LEAF-D18.md`（605行、2026-12-13確定）。水準は次数≤16（PR #1943、読み監査PASS）。
範囲: unibranch のみ。multibranch は対象外（zero credit、32R-82）。台帳行の正式処理
（32-01センサス未完）を超えた主張はしない。
照合結果は `AUDIT-CHECKS-D18.md`。リポジトリへの配置・PRはユーザー承認待ち。

## 節ごとの主張 → 一次記録

| リーフ節 | 主張（要旨） | 一次記録 |
|---|---|---|
| Scope・§0 | unibranch限定、multibranch分離・park、センサス未完 | 32R-82、32R-83（自宅PC `claudework/stage32_research/` 原本）、PR #1943 |
| §1 | 代表元1,391,809、GLPK h⁰内訳、μ後48,195、odd-contact後21,656、層別表 | 32R-60/70/81/83、`D18-REMAINING.md` §§0,4、`mu1820/pf18.txt` |
| §2 | 「16と同じ」=骨格・述語、実行差分6項目 | `GATE-D16-REPRO.md`、`gate-d16/GATE2-REPORT.md`、各設計文書（下記） |
| §3 | h⁰=1: 44,350→19,799、containment −8,221、11,578件全て bound≥2 | 32R-85、`D18-REMAINING.md` §1、`stoll/d18/h1_cont.json` |
| §4.1 | fix0 371/371 fixed-in-char0 | `fix0-cg/STATE.md` §1 |
| §4.2–4.3 | ペンシル1,302、sx 3,005内訳、cg鎖1,803、open 0、gx不使用 | `PENCIL-TALLY-D18.md`（`pencil-tally-d18/TALLY-P18.json`）、`fix0-cg/STATE.md` 最終会計2026-12-06 |
| §4.4 | rf/hidden/bp/node/sb/idc/EXG 各段 open 0 | `h2h3-exec/H2H3-TALLY-D18.md`、`RESULT-H2H3.json`、`h2h3-exec/STATE.md` |
| §4.5 | scan 9,727、nr内訳、c0異常 m_663087_126 | `H2H3-TALLY-D18.md`、`h2h3-exec/STATE.md`（異常調査2026-12-07） |
| §4.6 | Type A: rf 22/22、nr 113/113＋誤分類1件、生成器欠陥2件 | `h2h3-exec/INDIVIDUAL-ARG-SPEC.md`、`INDIVIDUAL-ARG-STATE.md` |
| §5.1 | fix0 5/5 | `fix0-cg/STATE.md`、`H2H3-TALLY-D18.md` |
| §5.2 | ネット94ジョブ完走、候補点202、15ネット無候補 | `d18-nets/NETS-TALLY.md`（94 .out再集計、hash照合）、`d18-nets/STATE.md`、adapt diff 2件 |
| §5.3 | B1–B5、有限bad最終形1,539全閉鎖、記録差1件superset処分 | `H2H3-TALLY-D18.md`、`h2h3-exec/B7-BUILD-STATE.md` §10 |
| §5.4 | ネット行 scan 682、c0 682/682 | `H2H3-TALLY-D18.md` |
| §5.5 | scan family 10/10（先行5＋Type B 5）、ext 140因子、e_訂正 | `scanfam-exec/STATE.md`（Type B閉鎖宣言2026-12-11）、`TYPEA-Z-DESIGN.md`、`EXT-CONFIRM-DESIGN.md`、`SX-DESIGN.md`、`h2h3-exec/SCAN-FAMILY-D18-SPEC.md` |
| §5.6 | B7 121族（直線116＋非直線5）全閉鎖、caproute/bp2/δ会計、生成器バグ、audit (f) 210/210 | `h2h3-exec/B7-BUILD-STATE.md` §10、`B7-PROD-A/B/C/D/D2/E/F-STATE.md`、`B7-CAPROUTE-DESIGN.md`、`B7-BASEPOINT-DESIGN.md`、`B7-EXCEPTION-SPEC.md`、`B7-PLUSPLUS-AUDIT.md`、`B7-SPEC.md`、`B7-FAMG-D18-SPEC.md` |
| §5.7 | B4 50/50、D-check 64/64確定、34ブロックE経路全verdict | `INDIVIDUAL-ARG-STATE.md`、`B7-PROD-E-STATE.md` |
| §6 | h⁰=4 μ除外、no-decomposition 126件 m=4で h⁰=0 | 32R-82、32R-89、`D18-REMAINING.md` §4 |
| §7–§8 | 残作業3項目、確認項目11項目 | 本索引＋`AUDIT-CHECKS-D18.md` |
| §8.2–8.5 | 上限変更・構築生成器・ネット再開/Z1適応・hp事故 | `fix0-cg/STATE.md`、`h2h3-exec/STATE.md`、`d18-nets/STATE.md`、各設計文書 |
| App. A | 監査パッケージ目次（CONTRACT/PAPER/RESULT/AUDIT-REQUEST/MANIFEST/code/results/logs） | d16 `management/d16-all-classes/` が雛形。RESULT.json統合・MANIFEST生成は配置時 |
| App. A.3 | 32R-86項目2 幾何証明（未執筆） | `AUDIT-CHECKS-D18.md` §32R-86 参照 |
| App. B | 出典一覧 | リーフ本文のとおり |

## パッケージ組み立ての残り（配置時、ユーザー承認後）

- RESULT.json の統合（`RESULT-H2H3.json`、`TALLY-P18.json`、nets tally、scanfam TALLY、B7会計JSON群、32R-85/89記録）。
- MANIFEST-sha256.txt 生成。code/・results/・logs/ の収集（原本は自宅PC `claudework/stage32_research/stoll/` と作業ツリー。PC使用が要るため受け渡し先と調整）。
- CONTRACT.md / AUDIT-REQUEST.md はリーフ §§0,7,8 から起こす。
