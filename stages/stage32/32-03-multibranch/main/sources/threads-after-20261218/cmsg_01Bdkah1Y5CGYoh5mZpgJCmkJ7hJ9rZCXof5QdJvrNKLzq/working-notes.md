# 監査スレッド: 偶奇の規則と H_strat（2026-12-17）
- 結果は AUDIT-PARITY-HSTRAT.md。総合 条件つきPASS（理由1の推論FAIL、理由2・3 PASS）。
- 再計算: scripts/nvind.py（指標＋包除、元スレッドと別経路）で n≤45 全一致。n=49,53 は background で走らせたが未確認。
- 未了: 表し方の数が2以上になる n（297 以降）での規則の検証は計算量的に今は無理。
