# 主張1 区画 c1_10000_01010111 の解き直しと全葉の証明書（自宅PC, 2026-12-26〜27）

監査用。ブランチ claude/s44-integrality-fix の 08747a977 にある正確な検証器（../../c2N/exact2d.py の solve_any。
d6648efdd 以降は変更なし）と同じ分枝を、保存点なしで最初から回し、全節点を書き出した。

- 入力: `c1_10000_01010111.pkl`（../out_c1h/inst/ のものをそのまま複写。mkC1b.py・groups_comb.pkl の組 2000。
  sha256 34093f1e883d2d3a3862b80431f9ce8215b4e50aad34f291b877fa99ea1d4825）
- 実行: `python3 certdump.py c1_10000_01010111.pkl`（WSL, 1 プロセス, 3537 秒）
- 結果（summary.txt）: nodes 51419, leaves 25710, 有理点なしで切った節点 0, **fail 0**, left 0。
  方法の内訳: handelman 25707, cg_empty 3。正規化できない正の項 4 個は落とした（下からの見積もりで健全）。
  節点数・葉の数は前回の run1x.py（../out_c1h/summary.txt: nodes 51419 leaves 25710）と一致。
- 証明書: `certs/part_NNNN.jsonl.gz`（1 行 1 葉、計 25710 行）。形式は certdump.py の先頭の説明のとおり。
  各証明書は書き出す前に、有理数で恒等式・非負性を確かめている（assert）。
- 注意: 葉の F は solve_any と同じく、落とした正の項を含まない（本当の Δ 以下）。mods は葉で使った余りの条件。
