# 小さい補題（stage32-03 真ん中）

H_strat は当面狙わず（2026-12-16 の方針）、(C2) の残りの対を減らす小さい補題の記録を置く場所です。状態: 作業記録、credit 0。監査は Claude のみ。

| ファイル | 中身 | 状態 |
|---|---|---|
| `S44-PER-PRIME.md` | S44（{a,a,r,r} 型の対の区別に要る大小比較）を素数ごとに厳密に確定した表。帳簿の範囲 p=17〜41 は全 a で成立 | 計算機証明・未監査（H_strat と S44A の補題を前提） |
| `S44-ALL-D-STATUS.md` | 全次数（全 p）に向けた状況: a=1 は条件つき PASS、a=2 は式の計算機援用証明、a≥3 は大きい d の誤差評価が未完 | 筋・未監査 |
| `s44-scripts/` | 計算に使ったスクリプト（fast61.py, neg.py, adjo.py） | — |

元のノート: `../sources/threads-after-20261218/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/SMALL-ELL-SHAPES.md` の §113〜§130（12-17 までの写し）。12-22 の計算（ノート §131）は `S44-PER-PRIME.md` にまとめています。
