# EXP17 — Stage29 全棚卸し（INVENTORY）

- 日付: 2026-11-21
- 対象: `~/workspace/perfect-cuboid-game/stages/stage29/`（38 サブディレクトリ + トップレベル 8 ファイル = 46 単位、319 ファイル、約 1.9MB）
- 方法: 読み取り専用。各単位の result.md / audit.md / audit-state.json / controller 系を優先して読み、分類には必ず証拠パスを付けた。リポへの変更は一切なし。

## Trap-B ライン（本実験の有限主張）

> 有限主張 = 「stage29 の全サブエリア（38 サブディレクトリ + トップレベルファイル）が証拠ポインタ付きで分類されること」。停止条件 = 全サブエリアをカバーした時点で終了。これは地図作業であり、ゴールに接続した数字（約 3100 倍の物差し）は動かさない。価値は、現在の作業が自覚していない資産・古い主張・荷重を支える依存関係の発見にある。

## 集計

| 状態 | 件数 | 内訳 |
|---|---:|---|
| AUDITED（監査記録があり PASS） | 43 | サブディレクトリ 37 + トップレベル 6 |
| SUPERSEDED（後継に吸収・状態記述としては失効） | 3 | 29-num-import、roadmap.md（状態記述として）、controller.json |
| KILLED（サブエリア単位） | 0 | 下記「分類方法の注意」参照 |
| OPEN-ALIVE（作業パッケージとして） | 0 | Stage29 は閉鎖済み。生きている中身は 13 カーネル + 16 dormant（29-16/29-17 が保管） |
| UNKNOWN | 0 | 全単位に判読可能な状態記録があった |

Stage29 全体の最終状態: **CLOSED**（`29-17/result.md`: `STATUS=AUDITED_STAGE29_CLOSED`、監査 `PASS_AFTER_BOUNDED_STATE_TRANSITION`、PR #1326 マージ可）。完全直方体問題自体は OPEN のまま、存在・非存在の主張なし。

## 本表（サブディレクトリ 38 件）

状態はすべて当該ディレクトリの `audit.md` の判定に基づく。証拠欄は `stages/stage29/` からの相対パス。

| 単位 | 何をしたか | 状態 | 証拠 |
|---|---|---|---|
| 29-01 | Stage16–28 の認証済み population 面と Stage28 閉鎖を凍結する「地図ロック」と研究契約 | AUDITED | `29-01/audit.md`（PASS_AFTER_REPAIR） |
| 29-02-work-import | 外部研究の独立 intake と、最近の非存在主張への敵対的スクリーン台帳 | AUDITED | `29-02-work-import/audit.md`（PASS_AFTER_BOUNDED_REPAIR）、`nonexistence-claims-ledger.md` |
| 29-02 | 新基盤スクリーニング：基盤 F1–F8 とアダプタ群の監査付き確定 | AUDITED | `29-02/audit.md`（PASS）※result 冒頭は pending 表記のまま（フラグ S2） |
| 29-02a | 端点曲面の文献ロック：(2,2,2,2) 完全交叉・一般型 K²=16・Euler K3 ブリッジ | AUDITED | `29-02a/audit.md`（PASS）※同上 |
| 29-02b | joint V4 被覆の幾何 preflight：bidouble cover、商ダイヤモンド | AUDITED | `29-02b/audit.md`（PASS_AFTER_BOUNDED_REPAIR）※同上 |
| 29-02c-LG2 | 低種数・有限 Picard 還元（176/192 列挙 preflight） | AUDITED | `29-02c-LG2/result.md`（AUDITED_PASS）、`audit.md` |
| 29-02d | Beauville 不規則被覆の Q 降下、Bolza/Albanese 目標、twist/Selmer への絞り込み | AUDITED | `29-02d/audit.md`（PASS_AFTER_BOUNDED_REPAIR）、PR1297 で discharged |
| 29-02e | 端点 L 関数／座標 K3 の modular 再照合（Frobenius trace oracle、計算検証付き） | AUDITED | `29-02e/audit.md`（PASS_AFTER_BOUNDED_REPAIR）、`trace-check-output.md` |
| 29-02f | 物理開集合の境界と Brauer 還元（境界 72 成分台帳、奇素 Brauer） | AUDITED | `29-02f/audit.md`（PASS_AFTER_BOUNDED_REPAIR） |
| 29-02g | modular M(4,8)／Q 降下の統合（欠陥軌道、8-congruence firewall） | AUDITED | `29-02g/audit.md`（PASS_AFTER_BOUNDED_REPAIR） |
| 29-02ha | 7 直線 sign/Kummer 被覆（F7）の基礎化：配置・ノードの厳密検査 | AUDITED | `29-02ha/audit.md`（PASS_AFTER_BOUNDED_REPAIR） |
| 29-02hb | Campedelli 商の基礎化：核検査、2 軌道分類 | AUDITED | `29-02hb/audit.md`（PASS_AFTER_BOUNDED_REPAIR） |
| 29-02hc | non-Fano／Hirzebruch 認識アダプタ（Q(i) 上、明示的 Q twist 付き） | AUDITED | `29-02hc/audit.md`（PASS_AFTER_MATERIAL_REPAIR） |
| 29-02hd | 広域独立基盤スクリーン：第 9 基盤は「この pass では」認定されず mining stop 到達 | AUDITED | `29-02hd/audit.md`（PASS_AFTER_BOUNDED_REPAIR）。範囲限定の否定的結論であり H 名前空間は再開可能と明記 |
| 29-03 | 基盤バックフロー決定とブリッジキュー（KUM3A/B、KUM4、PESCH1）のロック | AUDITED | `29-03/audit.md`（PASS_AFTER_BOUNDED_REPAIR） |
| 29-04 | population のホスト／述語／条件コスト行列（Stage14 endpoint 補遺含む） | AUDITED | `29-04/audit.md`（PASS_AFTER_MATERIAL_REPAIR） |
| 29-05 | 依存・等価・ルート所有権と二重課金台帳（route-registry が正） | AUDITED | `29-05/audit.md`（PASS_AFTER_MATERIAL_REPAIR）、`29-05/route-registry.json` |
| 29-06 | 基盤統合：endpoint-hub graph の構築 | AUDITED | `29-06/audit.md`（PASS_AFTER_MATERIAL_REPAIR）、`endpoint-hub-graph.json` |
| 29-07 | sign tower／joint V4／population ブリッジ：KUM3A・KUM3B・KUM4 を discharged | AUDITED | `29-07/result.md`（KUM3A/B・KUM4=DISCHARGED）、`audit.md`（PASS） |
| 29-08 | パラメータ化・ファイブレーション・被覆アトラス。Peschmann crosswalk と**全原始 Euler brick 被覆定理**を discharged | AUDITED ★荷重 | `29-08/audit.md`（PASS_AFTER_MATERIAL_POSITIVE_REPAIR）、`result.md` §2、`route-registry-audited.json`（R29-PESCH-COV=DISCHARGED） |
| 29-09 | 完全端点の局所算術：7 線形形式の局所密度、branch valuation 台帳（Δ₂=1/53760 の素材） | AUDITED | `29-09/audit.md`（PASS_AFTER_BOUNDED_REPAIR） |
| 29-10 | 全体・K3 攻撃ポートフォリオ | AUDITED | `29-10/audit.md`（PASS_AFTER_BOUNDED_REPAIR） |
| 29-11 | 商・降下・modular 攻撃ポートフォリオ。均一 Selmer 閉鎖は「見つからず」と記録 | AUDITED | `29-11/audit.md`（PASS_AFTER_BOUNDED_REPAIR）、`29-11/result.md` §twist/Selmer |
| 29-12 | 合同局所・パラメータ・相互作用攻撃ポートフォリオ。唯一の GREEN ルート J12-POP-INTERACTION を含む | AUDITED | `29-12/audit.md`（PASS_AFTER_MATERIAL_POSITIVE_REPAIR） |
| 29-13 | StageA2 手法の生存ルートへの移転 | AUDITED | `29-13/audit.md`（PASS_AFTER_MATERIAL_POSITIVE_REPAIR）※result 冒頭 pending（フラグ S2） |
| 29-14 | 自然スライス・商・被覆テスト | AUDITED | `29-14/audit.md`（PASS_AFTER_BOUNDED_POSITIVE_REPAIR）※同上 |
| 29-15 | 端点兵器庫の再照合：46 件フロンティアを 4 クラスに分類し Class-1 を実行、事後監査付き | AUDITED | `29-15/audit.md`（PASS_AFTER_MATERIAL_POSITIVE_REPAIR）、`post-work-audit.md`、`open-receiver-triage.json` |
| 29-16 | 残余レシーバ圧縮（46 → 13 カーネル）とルートポートフォリオ、dormant 在庫の保管 | AUDITED | `29-16/audit.md`（PASS_AFTER_BOUNDED_SEMANTIC_REPAIR）、`active-kernel-ledger.json`、`inactive-inventory.json` ※result 冒頭 pending（フラグ S2） |
| 29-17 | 最終ハンドオフと Stage29 閉鎖。13 カーネルを凍結し post-stage29 研究 OS を提示 | AUDITED | `29-17/audit.md`（PASS_AFTER_BOUNDED_STATE_TRANSITION）、`final-handoff.json`、`post-stage29-research-os.md` |
| 29-num-audit | 数値トラック（num1 の B=1e9 拡張）の監査 | AUDITED | `29-num-audit/audit.md`（PASS_AFTER_BOUNDED_REPAIR） |
| 29-num-import | 数値サイドトラックの mainline 統合記録（PR 1291/1294/1296、マージ済み） | SUPERSEDED | `29-num-import/result.md`。内容は `numerical-ledger.md`（R04）が継承 |
| GAP_SCAN_FINAL | 終端逆スキャン：フロンティア保存を確認、外部主張スクリーン（Taha 却下／Shlygin 隔離／Yelle 範囲限定） | AUDITED | `GAP_SCAN_FINAL/audit.md`、`audit-state.json`（PASS_AFTER_BOUNDED_EXTERNAL_SCREEN_REPAIR） |
| gap-scan-a | ロードマップレビュー A：STILL_VALID | AUDITED | `gap-scan-a/audit.md`（PASS_AFTER_BOUNDED_REPAIR） |
| gap-scan-b | レビュー B：STILL_VALID。見落とされていた Stage14 端点系（VALID_MISSED_COROLLARY）を発見 | AUDITED | `gap-scan-b/audit.md`（PASS_AFTER_MATERIAL_POSITIVE_REPAIR） |
| gap-scan-c | レビュー C：STILL_VALID、ルート色分類（GREEN/AMBER/RED/MERGED）の確定 | AUDITED | `gap-scan-c/audit.md`（PASS_AFTER_MATERIAL_POSITIVE_REPAIR） |
| num1 | M3 センサス（奇辺・約数列挙）、B ≤ 1e9、M3(1e9)=4362 | AUDITED | `29-num-audit/audit.md` 経由で監査。`num1/result.md`、`data/m3_census_manifest.json` |
| num2 | N2 センサス拡張、B ≤ 1e9 で N2=4566、T（完全直方体ヒット）=0 | AUDITED（証跡最弱） | `num2/result.md`、`numerical-ledger.md`。専用 audit.md が無く、29-num-audit の対象名は num1（フラグ L2） |
| num3 | M2 センサス（Möbius 集計カウンタ）、M2(1e9)=51,379,127,865、独立な直接列挙と一致 | AUDITED | `num3/audit.md`（PASS）、`num3/result.md` |

## 本表（トップレベル 8 ファイル）

| 単位 | 何か | 状態 | 証拠・備考 |
|---|---|---|---|
| roadmap.md | R2 ロードマップ（計画・ポリシー・ファイアウォール） | SUPERSEDED（状態記述として） | 冒頭は R2 改訂時点の宣言で、29-03 以降の完了印がない。ポリシー本文は今も規範的だが、「現在地」は 29-17 が正（フラグ S4） |
| roadmap-r2-audit.md | R2 ロードマップ監査（PR #1307） | AUDITED | PASS_AFTER_MATERIAL_REPAIR / PASS |
| roadmap-r2-audit-contract.md | 上記監査の契約 | AUDITED | 同上監査の一部 |
| roadmap-r2-controller-delta.json | R2 時点の controller 差分記録 | AUDITED | 同上 |
| controller.json | ステージ全体 controller | SUPERSEDED ★STALE | `/status = 29_07_AUDITED_PASS_PENDING_MERGE_READY_FOR_29_08`、`/current_item = 29-07` で停止。閉鎖を反映せず、29-17 へのポインタもない（フラグ S1） |
| numerical-ledger.md / .json | 有限厳密数値台帳 R04（M2/N2/M3/P パネル、B ≤ 1e9、P(B)=0 は有限証拠のみと明記） | AUDITED | 台帳自体が正の入口。出典は num1–3（監査済み） |
| 29-02-suffix-numbering.json | 29-02 接尾辞名前空間の割当ポリシー | AUDITED | 29-02 系監査の範囲内のポリシー記録 |

## 分類方法の注意（KILLED = 0 について）

Stage29 の設計では、各サブエリアは「実行して監査を受ける作業パッケージ」であり、エリア単位で殺されることはない。ルート／レシーバ単位の打ち切りはエリア内部の登録簿で行われた：29-05 の route-registry（RED/MERGED の確定）、gap-scan-c の色分類、29-15 の 4 クラス分類（Class-4 dormant 16 件は「殺害」ではなく再活性化トリガー付きの駐車）、29-16 の圧縮。エリア単位で否定的結論を持つのは 29-02hd（第 9 基盤なし、ただし「この pass では」と範囲限定され H 名前空間は再開可能）のみ。

## stage35-ex／−30 との接続

### 荷重依存：29-08 被覆定理 — 引用照合済み ✓

- stage35-ex の E1 同値性の逆向き（完全直方体が存在 ⇒ E1 が偽）は、Stage29-08 の監査済み定理「すべての原始 Euler brick は gcd 正規化された Master-Hit である」に依存する（`stage35-ex/review-20261112/CONTINUATION-JUDGEMENT.md` §Q5、`STAGE35EX-FROZEN-20261112.md`）。
- 29-08 の現状態と照合した：`29-08/route-registry-audited.json` で `R29-PESCH-COV = DISCHARGED`（"all primitive Euler bricks are gcd-normalized Master-Hits by independently audited reduction theorem"）、`29-08/result.md` §2 で監査が arXiv:2604.28072 の Theorem 2.4 を独立に再導出して受理、監査判定 PASS_AFTER_MATERIAL_POSITIVE_REPAIR。**引用は 29-08 の現状態と一致する。**
- 注意点（フラグ L1）：出典論文同士（arXiv:2604.28072 と 2605.00573）は適用範囲について矛盾する記述を持ち、29-08 自身が `PESCHMANN_SOURCE_CONTRADICTION_PRESENT=true` と記録している。被覆定理は文献ではなく**この監査の独立再証明**によって立っている。35-ex の土台はこの 1 件の監査に集中している（監査自体は再導出付きで強いが、単一障害点ではある）。
- さらに 35-ex の E1 そのものは、29-08 §3／登録簿の `R29-PESCH-E1`（= 凍結カーネル `K16-C3-PESCH-EXPONENT-ONE`）と同一の予想である。両側とも「未証明・信用なし」で一致。つまり stage35-ex は、stage29 が凍結した 13 カーネルのうち**この 1 件を引き継いだ**ステージと位置づけられる。
- 35-ex 側の小さな不整合（フラグ S5）：`stage35-ex/MAIN-START-HERE.md` 21 行目は E1 を今も "weaker replacement theorem" と呼ぶが、35-ex 自身の 2026-11-12 監査（`review-20261112/AUDIT-CLAUDE-20261112.md`）はこの語が強さについて誤りだと指摘済み。stage29 側の問題ではないが、荷重引用の入口文書に古い言い回しが残っている。

### その他の接触点

- **Master-Hit**：29-08 全域（`peschmann-exact-crosswalk.md`、`coverage-atlas.json`、`fibration-crosswalk.md`）が定義と被覆の本拠。29-10/audit.md、29-12/audit-contract.md にも言及。
- **Selmer**：29-11（属 2 Selmer／Cassels–Tate の道具では物理的無限族の均一閉鎖は得られない、と否定的に記録）、29-02d（Albanese を twist/Selmer/MW 算術へ絞り込み）。いずれも −30 の C29（種数 52） の Sel² とは**別対象**。
- **類群**：次数 105 の stem field K や Cl(O_K) の扱いは stage29 内に**存在しない**（Campedelli 等の "class" は別概念）。
- **符号付き指数排除**：stage29 に ±18／+12／+30／−30 のような個別排除はない。それは 35-ex 独自の成果。stage29 側にあるのは Peschmann E1 の含意構造と、有限検証を定理に格上げしないファイアウォール（`FINITE_VERIFICATION_IS_NOT_THEOREM`）のみ。

## 明示質問への回答

### Q1. stage35-ex 再開条件（1）「非 indexed → indexed 帰着（または非 indexed を直接扱う定理）」に触れるものはあるか？

**ない。** stage29 内に "indexed" の語彙自体が存在しない（唯一のヒットは num3 の面タイプの index 付けで無関係）。Ward 帰着の indexed／非 indexed の区別は stage33／35-ex 内部の構造であり、stage29 の被覆定理（すでに消費済み）がその代わりを務めることはない。隣接資産として 29-08 §4 の May Mordell-Weil ファイブレーション（全 Euler 周辺アトラスとしての被覆と、持ち上げ判定条件、ただし `R29-PESCH2` は OPEN）があるが、これはパラメータ化側の話であり Ward 帰着ではない。29-07 で discharged された KUM ブリッジも population／subcover incidence の話で、非 indexed 点の帰着ではない。

### Q2. 再開条件（2）「HIGH に対する一様な相関上界」に触れるものはあるか？

**その形では、ない。** stage29 には相関・相互作用の認証済み結果がある：29-01 が輸入した Stage27 の回廊（2 面条件付き空間生存の正の発散的増強）、唯一の GREEN ルート J12-POP-INTERACTION（認証済み population／生存定理、`P(B) <<_ε B^(1/2+ε)` 等。ただし 29-17 自身が「GREEN は population 定理の認証であって端点決定ではない」と明記）、29-02 の F4 cross-quotient 相関、29-09 の局所密度。しかしこれらは直方体 population の測度上の結果であり、35-ex の HIGH（Master-Hit 層別における相関）とはレシーバが異なる。しかも stage29 自身のファイアウォールが跨測度の格上げを禁じている（`29-02/reuse-preflight.md`：SR-STR-169 相関ゲートは跨測度では凍結、29-09 の明示的アダプタなしに再照合不可）。population 側の終端問題自体も未解決のカーネルとして残っている（`K16-C3-M3-LOCAL-TO-GLOBAL`、`K16-C3-TERMINAL-P-OVER-M3`、`P_OVER_M3_SCALE_KNOWN=false`）。結論：HIGH への一様相関上界を discharge する資産は stage29 に無く、隣接資産の移転には新しい厳密アダプタが前提になる。

### Q3. EXP15 のブロッカー「Cl(O_K)[2] の生成認証」に触れるものはあるか？

**ない。** stage29 は次数 105 の stem field K、種数 52 曲線 C29、Cl(O_K)[2] のいずれも扱っていない。Selmer への言及は属 2 twist 族（29-11）と Bolza／Albanese twist（29-02d）についてであり、しかも 29-11 の結論は「均一 Selmer 閉鎖は見つからなかった」という主題的に平行な否定的記録である。生成認証を与えるものは stage29 のどこにもない。

## フラグ

### (a) TREASURE 候補 — 後続作業に引き継がれていない資産

1. **凍結された 13 カーネルのうち 12 件**（`29-17/final-handoff.json`、`29-16/active-kernel-ledger.json`）。35-ex が引き継いだのは PESCH-E1 のみ。特に Class-2 の計算系 4 件（`K16-C2-LOWGENUS-PICARD-PRODUCTION`、`K16-C2-MODULAR-S4-ACTION`、`K16-C2-BRAUER-EXPLICIT-CHAIN`、`K16-C2-EXT-E-INTEGRAL-CERTIFICATION`）は原理的に実行可能な側で、29-17 の研究 OS は「13 カーネルから再開せよ」と明示しているのに、現在の作業（35-ex／minus30-lab）の台帳には現れない。
2. **dormant Class-4 レシーバ 16 件**（`29-16/inactive-inventory.json`）。全件に明示的な再活性化トリガーが付いた「駐車中の資産」。設計上の引き継ぎ待ち。
3. **R29-PESCH2**（`29-08/result.md` §4）：May MW ファイブレーションの有界クラスと偏極の照合。荷重エリア 29-08 の内部に OPEN のまま残るレシーバで、35-ex 側の記録にも拾われていない。
4. **有限センサス・パネル num1–3**（B ≤ 1e9 の M2/N2/M3 厳密値、`numerical-ledger.md`）。再利用承認は stage29 内部（29-04、29-08）向けに書かれており、後段ステージの回帰・負の対照として使える厳密資産。
5. **gap-scan-b が発見した Stage14 端点系**（`STAGE14_ENDPOINT_COROLLARY=VALID_MISSED_COROLLARY`）。スキャンが掘り起こした「見落とされていた系」の記録。

### (b) STALE リスク — 「現状」の顔をした古い主張

1. **S1（最重要）：`controller.json`** の `/status` と `/current_item` が 29-07 で停止し、Stage29 の閉鎖を反映していない。入口でこれを読むと「29-08 の直前で作業中」に見える。実態は per-item の `controller-delta.json` 群と 29-17 が正であり、root controller には後継へのポインタがない。EXP16 で見た失敗モードそのもの。
2. **S2：result.md 冒頭の状態ブロックの陳腐化**（29-02、29-02a、29-02b、29-13、29-14、29-16）。冒頭は `SUBMITTED_PENDING_FRESH_AUDIT`／`AUDIT_VERDICT=PENDING` のままだが、各 audit.md は PASS を記録している。過小表示の方向だが、result.md だけを読むと未監査に見える。
3. **S3：29-01 の有限基線**。`29-01/result.md` §2 は認証済み地図として `P(B)=0 for B<=500000000`（Stage14 オラクル）を掲げるが、numerical-ledger は B ≤ 1e9 まで拡張済み。入口文書の数字が後継台帳より古い。
4. **S4：roadmap.md** の逐次リストは 29-01／29-02 にしか COMPLETE 印がなく、29-03 以降の完了が読み取れない（計画文書としては正常だが、状態確認に使うと誤読する）。
5. **S5（35-ex 側）：** `stage35-ex/MAIN-START-HERE.md` の "weaker replacement theorem" 表現（上記接続節参照）。35-ex 自身の監査が誤りを指摘済みだが入口文書に残存。

### (c) 荷重に対して監査が弱いもの

1. **L1：29-08 被覆定理**（上記）。監査は独立再導出付きで強いが、出典文献が自己矛盾しており、35-ex 全体の同値性主張がこの単一監査に集中する構造的リスクがある。「監査が弱い」のではなく「単一障害点」として記録する。
2. **L2：num2**。N2(1e9)=4566 は台帳で canonical とされるが、num1／num3 と違い専用 audit.md がなく、29-num-audit の対象名も num1 のみ。3 トラック中で監査証跡が最も薄い。
3. それ以外で「使われ方に対して監査が弱い」ものは見つからなかった。特に J12-POP-INTERACTION の GREEN は 29-17 自身が population 定理限定と明記し、過大な使われ方をしていない。

## 結論（1 行）

Stage29 は 46 単位すべて証拠付きで分類でき、実質的に「全面監査済み・閉鎖済み」だった。最大の発見は、stage35-ex 全体の前提である E1 同値性が 29-08 の被覆定理 1 件に載っており（引用は現状態と一致し監査も再導出付きで強いが、出典文献は矛盾し単一障害点）、そして stage29 が凍結した 13 カーネルのうち 12 件は誰にも引き継がれていないこと。物差し（約 3100 倍）は不動、credit なし。
