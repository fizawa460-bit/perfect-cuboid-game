# 自宅PC計算結果の回収（2026-12-18 19:06 JST〜）

ユーザーが自宅PCを起動。SSH接続成功（DESKTOP-39B3MEH）。読み取りのみ、元のファイルは変更・削除していない（探索用に置いた search_pc*.ps1 は削除済み）。

欠落リストは PR #1951（マージ済み main）の `stage32-03-middle/home-pc/HOME-PC-MISSING.md`。

## 見つかった場所

`C:\Users\fizaw\claudework\stage32_p11_orbits\`（2026-12-13〜17 の作業フォルダ）

- `RESULTS.md` 78,366バイト、2026-12-17 19:54更新、1,067行。§1〜§24。引用されていた §13・§14・§17・§18・§22.2・§23・§23.1 すべて実在。
- `oddlift/` に c8・c9・c10 の出力JSON（c8_13_17_k4、c9_13_{29,37,41}_k{4,5}、c10_13_{29,37,41}_4_*）。p=13 の k=4（ℓ=17・29・37・41）と k=5（ℓ=37・41）の生出力が揃う。
- `scripts/braidorb.py` と出力の記録は RESULTS.md §16（p=11 全型で純組みひも軌道1つ、本命86,284含む。p=7公表値784・3,080・8で検算済みと明記）と §17.2・§20。ログ `logs/braid_574816.log`（574,816本層 TRANSITIVE）等。
- p=11 の12本層の式は RESULTS.md §11（n₀の11進付値、e=12）と `data/minpoly_11_0055_*.json`。
- X147 は RESULTS.md §8：p=7では成功、p=11 (1,1,4,4) には消去多項式が作れず使えない、と明記。道具は `scripts/facmod.gp`・`scripts/subsums.py`。

## 回収したもの

`hidden_files/home-pc-recovery-20261218/`（約200KB、21ファイル）:
RESULTS.md、README-PROGRESS.md、p13_braid_results.json、oddlift/ の c8・c9・c10 JSON 8件、logs/ 5件、data/ の minpoly・p13_braid_home JSON 4件、scripts/braidorb.py。

回収していないもの（PC上に残っている）:
- `data/` 全体 299ファイル約6.0GB（braid_*.pkl 等。39MB級が複数）
- `p13_braid_state/` 25ファイル約1.2GB
- `oddlift/` の分割出力 12,304ファイル（parts系）
- `cent/` 70ファイル（中心化群、§24は途中で中止と明記）

## 見つからなかったもの（探した範囲: claudework 配下の stage32_p11_orbits・stage32_research・perfect-cuboid-game）

- `pc-x147-x148/` フォルダ、`jordan_check.py` の結果、`factor_degrees.py`・`subset_sums.py`・`sigma_check.py` の出力。X148・ジョルダン判定は実行された形跡がこの範囲では無い。X147 の実質は RESULTS.md §8 と subsums.py 側にある。

## 依存する主張への影響

- C-11（p=13 (C2) 残り5対）: RESULTS.md §22.1（1335/1533・0345/0435 は ℓ=41）、§23（1344/1434 は ℓ=37）、§23.1（2334/2433 は ℓ=41）、§21（1245/1425 は ℓ=37）の本数が原本で辿れるようになった。生JSONも回収済み。ただし RESULTS.md 自身が「数値の裏づけであり証明ではない」と明記。独立再計算・監査はまだ無い。HOME-PC-MISSING の監査順1（AUDIT-3方式の再現）が次の手。
- D-2（X147 は p=11 で不可）: §8.2 に理由つきで記録あり。監査はまだ。
- X148・ジョルダン: 結果なしのまま。OUTCOME-TABLE の分岐は未確定のまま。
- P-11（p=11 全型で純組みひも軌道1つ）: §16 に表と検算あり。監査はまだ。
- P-12（12本層）: §11 と minpoly JSON で辿れる。

物差しは不動（閉じた行1/6、H_strat道具なし）。回収は欠落の解消であってゴール前進ではない。

## 次の手

1. 回収物をリポ `stage32-03-middle/home-pc/pc-results-20261218/` に足すPR（承認が要る）。大きい生データ（data 6GB等）は置き場所を相談。
2. HOME-PC-MISSING の監査順: C-11 の5対の独立再現 → X147 §8 の監査 → braidorb §16 の監査。
