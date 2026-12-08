# stage29 現況（別冊）— CURRENT-STATE-20261208

> **2026-12-08 状態サマリ**：stage30以降（stage32本体を除く）の最新状況はこのファイルにあります。入口は [MAIN-START-HERE.md](MAIN-START-HERE.md) です。

> **注記1（本体との関係）**：これは stage29 本体（凍結済み）には触れていない**別冊**である。stage29 本体は 29-17 で `AUDITED_STAGE29_CLOSED`／`CLOSED_ENDPOINT_SYNTHESIS_COMPLETE_RESIDUAL_RESEARCH_FRONTIER_FROZEN` として閉鎖・凍結されており、本ファイルはその凍結台帳（29-01〜29-17 の文書）を書き換えるものではない。stage29 への正式な再入場（reentry）は 29-17 の post-stage29-research-os.md が定める5条件のいずれかが必要であり、本ファイルの追加自体はその条件を満たさない（再入場ではない）。
>
> **注記2（情報源と main 照合）**：本ファイルのベースは main コミット `1885a258ef8c4ea220356214d1e8f76f2900ea55`（2026-12-07、PR #1926 のマージ時点）。棚卸しの一次文書は 2026-11-21 時点のローカルスナップショットに基づくが、2026-12-08 に main 上で対象17ステージ全フォルダについて 2026-11-21 以降のコミットを確認した。その結果、**stage35-ex を除く全ステージで変更はなかった**。stage35-ex は 2026-12-01 に minus30-lab batch 4（EXP17–EXP22 の実験記録）の追加があったが、状態文書に変更はなく状態は FROZEN のままである（stage35-ex の節に明記）。したがって各節の状態は、上記 main 時点の一次文書の表記に基づく。リポジトリ外のローカル作業は本ファイルの対象外。
>
> **注記3（stage34 の writeback について）**：stage34 は stage29 receiver への writeback 完了を自ステージの文書で宣言しているが、その writeback は「凍結された Stage29 台帳自体は書き換えていない」（`historical_stage29_ledgers_rewritten = false`）と明記されている。本ファイルの趣旨はまさにこの種のフィードバックを stage29 側で読める形にすることにある。

## 凡例・対応表（stage29 kernel との対応が記録にあるもの）

stage29 終了時点の active kernel は13件（Class-2：4、Class-3：9、29-17 final-handoff.json）。本棚卸しで「ステージ自身の文書に kernel 対応の記録があった」ものは次のとおり。記録が無いステージは推測で結びつけていない（各節に「記録なし」と明記）。

| ステージ | kernel（一次文書の表記） | receiver | 親ルート | 結果 |
|---|---|---|---|---|
| stage30 | K16-C2-MODULAR-S4-ACTION (Class-2) | R29-KUM5 | Q11-MODULAR | CLOSED（kernel閉鎖、defect除去0） |
| stage31 | K16-C2-EXT-E-INTEGRAL-CERTIFICATION (Class-2) | R29-EXT-CHANG-E | J12-PARAMETRIC | CLOSED |
| stage33 | K16-C2-BRAUER-EXPLICIT-CHAIN (Class-2) | R29-CAMP4 ほか8件 | Q11-BRAUER ほか | FROZEN（6/11） |
| stage34 | K16-C3-EXT-C-PRIMITIVE-DIVISOR (Class-3) | R29-EXT-CHANG-C | J12-PARAMETRIC | CLOSED（replacement route） |
| stage35 | K16-C3-MOVING-FIBER-ARITHMETIC (Class-3) | R29-FIB2 | J12-PARAMETRIC | PARKED |
| stage35-ex | K16-C3-PESCH-EXPONENT-ONE (Class-3) | R29-PESCH-E1 | J12-PARAMETRIC | FROZEN |
| stage36 | K16-C3-CAMPEDELLI-UNIFORM-TORSOR (Class-3) | R29-CAMP2 | Q11-CAMPEDELLI | FROZEN |
| stage37 | K16-C3-TERMINAL-P-OVER-M3 (Class-3) | — | — | FROZEN |
| stage32-ex5 | K16-C2-LOWGENUS-PICARD-PRODUCTION (Class-2) | R29-LG2 / LG2-EFF / LG2-MB | G10-LOWGENUS-PICARD | 進行中（MAIN側の主戦場は stage32 本体） |
| stage32 本体 | K16-C2-LOWGENUS-PICARD-PRODUCTION | R29-LG2 系 | G10-LOWGENUS-PICARD | 本別冊の対象外 |

対応の記録が無かったステージ：stage38、stageA1、stageA2、stage32-ex1、stage32-ex2、stage32-ex3、stage32-ex4、stage32-ex6。

残りの active kernel で、本棚卸しの対象ステージに対応付けの記録が無かったもの：K16-C3-ENDPOINT-EFFECTIVE-RATIONAL-POINT、K16-C3-BEAUVILLE-ONE-STEP-DESCENT、K16-C3-QWEB-CLIFFORD-OBSTRUCTION、K16-C3-M3-LOCAL-TO-GLOBAL（stage32 本体と stage32-ex5 が担う LOWGENUS を除く）。

---

## stage30 — CLOSED

- **状態**：`controller.json` の `status = STAGE30_CLOSED_NONOBSTRUCTIVE_MODULAR_KERNEL`、`stage30_closed = true`、監査 `PASS_STAGE30_CLOSED_NONOBSTRUCTIVE_MODULAR_KERNEL`。`final.md` 冒頭は `KERNEL_STATUS=CLOSED_COMPUTATIONAL_KERNEL`、`RECEIVER_STATUS=DISCHARGED_ACTION_COCYCLE_ADAPTER_ZERO_DEFECT_ELIMINATION`、`PARENT_ROUTE_STATUS=AMBER`、`PERFECT_CUBOID_CONCLUSION=NONE`。なお final.md は `MERGE_NOT_AUTHORIZED`、controller.json は `merge_allowed = true` と merge 可否の表記が食い違う（どちらが新しいか文書内日付では判定できない。CLOSED自体は一致）。
- **kernel対応**：K16-C2-MODULAR-S4-ACTION（receiver R29-KUM5、親ルート Q11-MODULAR）。
- **到達点**：全ユニット完走（30-01〜30-10、計13ユニット）。action/cocycle adapter が存在し、8個の marked defects は全て正確に attach されたが、除去は0件（`defect_elimination_count = 0`）。kernel と receiver は閉じるが親ルート Q11-MODULAR は AMBER のまま、physical endpoint の除外は未証明。閉鎖後の残 active kernel は12件（Class-2：3、Class-3：9）と記録。
- **再開条件・残義務**：stage30 自体の残作業は記録なし。親ルート側の未閉鎖のみ残る。
- **根拠**：`stages/stage30/controller.json`（schema V19 FINAL_CLOSED、日付記載なし）、`stages/stage30/final.md`（日付記載なし）、`stages/stage30/30-10/audit-state.json`。

## stage31 — CLOSED

- **状態**：`controller.json` の `status = STAGE31_CLOSED_DIRECT_QUARTIC_CERTIFICATION`、`stage31_closed = true`、監査 PASS。`final.md` は `STATUS=CLOSED_SELF_CONTAINED_CLOSEOUT`、`KERNEL_STATUS=CLOSED`、`PARENT_ROUTE_STATUS=AMBER`、`PERFECT_CUBOID_CONCLUSION=NONE`（final.md 自体への新規 hostile audit は NOT_RUN と明記）。
- **kernel対応**：K16-C2-EXT-E-INTEGRAL-CERTIFICATION（receiver R29-EXT-CHANG-E、親ルート J12-PARAMETRIC）。
- **到達点**：一発実行ユニット 31-01-XL が `AUDITED_ONE_SHOT_SUCCESS`、fallback（31-02〜31-05）は不発動。対象は prime-parameter Case-B Sophie–Germain thin subfamily のみ（`thin_family_only = true`）。quartic の integral points は完全列挙で6点 `(-1,±1), (1,±1), (11,±37)`、唯一の非退化再構成 (p,q)=(11,71) も receiver は空。閉鎖後の残 active kernel は11件（Class-2：2、Class-3：9）。前提依存だった Stage30 の監査PASS＋merge は充足済み（証拠 PR 1336）。
- **再開条件・残義務**：なし（閉鎖済み）。`C_TO_E_INTEGRALITY_TRANSFER = NOT_PROVED_NOT_NEEDED`（直接認証で bypass 済み、未証明のままが正式記録）。
- **根拠**：`stages/stage31/controller.json`（schema V5、日付記載なし）、`stages/stage31/final.md`（日付記載なし、closure PR #1338 への言及あり）、`stages/stage31/31-06/audit.md`。

## stage33 — FROZEN（2026-11-12）

- **状態**：最新の日付付き決定文書 `STAGE33-FROZEN-20261112.md`：「the user froze Stage33 on 2026-11-12」「STATE, ledger and credit flags are unchanged. Progress stays 6/11.」よって現在の正式状態は **FROZEN**。状態ファイル側は凍結前の表記のまま（`controller.json`：schema V62、`stage33_closed = false`、`stage33_progress = 6/11`、`current.unit = 33-12`、ACTIVE系表記）で、これは凍結文書が「STATEは変更しない」と明記しているためであり、書き換え漏れではない。controller と MAIN-STATE の leaf projection は未同期であることも MAIN-STATE 自身が記録している。
- **kernel対応**：K16-C2-BRAUER-EXPLICIT-CHAIN（children は台帳上 R29-CAMP4、R29-K3-RULED2、R29-BR0A/B/G、R29-BR2A/B、R29-NF-PHYS2。親ルート G10-K3-SIGN、Q11-CAMPEDELLI、Q11-BRAUER）。プログラム名は BRAUER-EXPLICIT-DAG。
- **到達点**：進捗 6/11 で停止。保持証拠として V34（J2-adapted Kummer column、1/10）が残る。凍結理由：(1) 有限 scope では退化有理点 P0 の存在と Harari の形式補題により Brauer–Manin 集合は常に NONEMPTY、(2) full scope では問題が完全直方体そのものと同値になり circular。よって Stage33 内のいかなる local–global 計算も新しい決定を生まない、と判定された。descent via covers（例：K16-C3-BEAUVILLE-ONE-STEP-DESCENT、étale-Brauer）は凍結の射程外と明記。
- **再開条件・残義務**：Restart rule（原文要旨）：「33-13 や U 上の Brauer–Manin 評価を再開しない。再開には、退化有理点に敗北しない仕組み（例：自明な有理点を持たないコンパクト化を持つ被覆）が必要。」
- **根拠**：`stages/stage33/STAGE33-FROZEN-20261112.md`（2026-11-12）、`stages/stage33/MAIN-STATE.json`（schema V54）、`stages/stage33/controller.json`（schema V62、日付記載なし）。

## stage34 — COMPLETE（receiver閉鎖・writeback完了）

- **状態**：`MAIN-STATE.json` の `status = COMPLETE_RECEIVER_CLOSED_AND_WRITTEN_BACK_NO_PARENT_ROUTE_CREDIT`、`current.next_exact_leaf = NONE_STAGE34_COMPLETE`。`final.md` は `RECEIVER_STATUS=CLOSED`、`KERNEL_STATUS=DISCHARGED_BY_STAGE34_REPLACEMENT_ROUTE`、`PARENT_ROUTE_STATUS=OPEN`、`PERFECT_CUBOID_CONCLUSION=NONE`（merge 可否の表記は final.md と MAIN-STATE で食い違うが、作業残なしは一致）。
- **kernel対応**：K16-C3-EXT-C-PRIMITIVE-DIVISOR（**Class-3**。receiver R29-EXT-CHANG-C、親ルート J12-PARAMETRIC）。当初の primitive-divisor 定理ルートではなく replacement route（direct rational point cover＋StageA2 の逐次因子降下＋低種数商）で discharge された。
- **到達点**：全7 fiber（q = 20/21, 80/39, 24/7, 84/13, 48/55, 20/99, 60/11）について `F_3(Q) ∉ Q^2` を証明し receiver 閉鎖（残存 square point 0、squareclass 削減 104→30→22→14→0）。**Stage29 への writeback も完了**（`stage29_writeback.complete = true`、証明書 `stages/stage34/34-09/stage29-receiver-writeback-certificate.json`。ただし凍結台帳自体は書き換えていない）。閉鎖後の残 active kernel は12件（Class-2：4、Class-3：8）と記録。親ルート J12-PARAMETRIC は OPEN のまま、parent-route credit なし。
- **再開条件・残義務**：なし。anti-loop：監査の取消、source mismatch、明示的なユーザー要求の場合のみ再開可。
- **根拠**：`stages/stage34/MAIN-STATE.json`（schema V24、日付記載なし）、`stages/stage34/final.md`（日付記載なし）。
- **注**：final.md §13 は writeback 時点の J12 残 kernel として K16-C2-EXT-E-INTEGRAL-CERTIFICATION を挙げるが、stage31 の記録では同 kernel は閉鎖済み。stage34 文書時点の frontier 記述として残っているものと解される（矛盾として明記する）。

---

## stage35 — PARKED

- **状態**：`MAIN-STATE.json` の `status = AUDITED_CLASS3_RETAINED_SHARPER_PARKED`、`current.unit = PARKED_CLASS3_RETAINED_SHARPER`、`current.next_exact_leaf = MATERIAL_REOPEN_ONLY`、`decision.classification = CLASS3_RETAINED_WITH_SHARPER_MINIMAL_THEOREM`、`stage35_closed = false`。
- **kernel対応**：K16-C3-MOVING-FIBER-ARITHMETIC（子 R29-FIB2、親ルート J12-PARAMETRIC）。選択ルートは TS-S-R3-Q1。
- **到達点**：35-01〜35-09 が ultra-hostile re-audit を通過。35-10 で Peschmann material を評価し、最強の新ターゲットを兄弟 kernel K16-C3-PESCH-EXPONENT-ONE（stage35-ex 側）へ routing した。最小定理ターゲット T35-R3-PHYS-EMPTY（全ての t>1 について U_t(Q) が空）は未証明のまま（`PASS_TARGET_LOCKED_NOT_PROVED`）。
- **再開条件・残義務**：再開は MATERIAL_REOPEN_ONLY（既解決でない新しい material condition が出た場合のみ）。R29_FIB2、J12_PARAMETRIC、stage35 のいずれも未閉鎖。
- **根拠**：`stages/stage35/MAIN-STATE.json`（schema V15、35-10 routing 後。暦日付の明記なし）、`stages/stage35/MAIN-START-HERE.md`。

## stage35-ex — FROZEN（2026-11-12 凍結、2026-11-21 時点サマリ）

- **状態**：**FROZEN**。最新の状態サマリ `CURRENT-STATE-20261121.md`（2026-11-21 時点）冒頭：「凍結中。所有者が 2026-11-12 に Stage35-EX を凍結した」。ただし正式権威は V74 / Goal4AK のまま不変で、`MAIN-STATE.json` の `status = ACTIVE_RESEARCH_AUDITED_INTERMEDIATE_NO_E1_CREDIT` は凍結によって変更されていない（凍結文書が「STATE, ledger and credit flags are unchanged」と明記）。状態判断は新しい方（凍結文書＋2026-11-21 サマリ）を採る。E1・Stage35・完全直方体への credit はなし。
- **kernel対応**：K16-C3-PESCH-EXPONENT-ONE（receiver R29-PESCH-E1、親ルート J12-PARAMETRIC）。
- **到達点**：監査済み到達点は 35EX-35_GOAL4AK（F_B = A31/B31 が materialize され hostile audit 済み、local evaluation が released されたが未計算。PR 1720）。−30 関係では監査済み到達点は row393（2026-11-08、ノルム ≤6768 の878小基底について個別零化628・形式残余181）。2026-11-10 の未監査再開 wave では残余181→175 と記録されるが「監査済みの到達点ではない」と同サマリが明記。物差し（最弱帯の倍率、約3100倍）は桁では動いていない。`E1_proved = false`、`R29_PESCH_E1_closed = false`。
- **再開条件・残義務**：凍結文書の Restart rule：「非indexed点を indexed 点に帰着する定理（または直接扱う定理）」か「HIGH の一様な相関上界」のいずれかが必要。P953 relation search、row394+ の class-group work、(−1, F_B) local evaluation の再開は禁止と明記。凍結理由の核心：E1 は完全直方体問題そのものと同値（弱い代替ではない）。
- **根拠**：`stages/stage35-ex/CURRENT-STATE-20261121.md`（2026-11-21）、`stages/stage35-ex/STAGE35EX-FROZEN-20261112.md`（2026-11-12）、`stages/stage35-ex/MAIN-STATE.json`（schema V74 GOAL4AK）。
- **main照合（2026-12-08）**：スナップショット以降、2026-12-01 に minus30-lab batch 4（EXP17–EXP22 の実験記録、コミット `6fc6b073`）が main に追加されたが、状態文書（`CURRENT-STATE-20261121.md`、`MAIN-STATE.json`、凍結文書）に変更はなく、状態は **FROZEN** のままである。

## stage36 — FROZEN（2026-11-12）

- **状態**：**FROZEN**。`STAGE36-FROZEN-20261112.md`：「the user froze Stage36 on 2026-11-12. It had been PARKED_PROVISIONAL since 36R-06 (2026-10-16). STATE, ledger and credit flags are unchanged, and R29-CAMP2 stays OPEN.」`MAIN-STATE.json` の `status = PARKED_PROVISIONAL` は凍結前の値のまま。ステージ全体を語る文書が存在するため、36-09系サブ項目を代表には使っていない。
- **kernel対応**：K16-C3-CAMPEDELLI-UNIFORM-TORSOR（receiver R29-CAMP2、親 Q11-CAMPEDELLI）。なお Stage38 から L3 候補（1G–1T、未査読）が 36R プログラムへ移管され、Stage36 と一緒に凍結されている。
- **到達点**：暫定分類は `CLASS3_RETAINED_WITH_SHARPER_CAMPEDELLI_THEOREM`。欠落定理は (T′)：「∀p∈Q∖{0,±1}: E_p(Q) ⊂ {t ∈ {0, ±1, ∞}}」で、(T′) ⇔ U(Q) = ∅（36R-04）。確定事実として、C_H(Q) は無限（商の空性は偽）、Brauer–Manin でも降下でも決定できない、と記録（いずれも外部査読前）。GitHub 側 36-09 系は歴史側の記録（固定パラメータ除外の登録簿224件等）で、active な NEXT ではないと current が明記。R29_CAMP2、Q11_CAMPEDELLI、endpoint はいずれも未閉鎖。
- **再開条件・残義務**：Restart rule：(1) 族 E_p に対する退化点を分離する一様定理、(2) 文献からの算術的 U_H 版 Campedelli 定理、(3) 一様な非可換 Chabauty、のいずれか。C_H(Q)=∅ 狙い、Brauer–Manin 狙い、固定 p 登録簿を増やすこと自体は禁止と明記。確定前要件として外部査読と独立な白紙生成（BLIND_REDISCOVERY）が残る。
- **根拠**：`stages/stage36/STAGE36-FROZEN-20261112.md`（2026-11-12）、`stages/stage36/MAIN-STATE.json`、`stages/stage36/ROADMAP-CURRENT.md`（Drive v3、2026-10-16）。

## stage37 — FROZEN（2026-11-12）

- **状態**：**FROZEN**。`STAGE37-FROZEN-20261112.md`：「the user froze Stage37 on 2026-11-12.」凍結前は RESEARCH_PRODUCTION_HOLD（2026-10-12 以来）。`MAIN-STATE.json` の `status = RESEARCH_PRODUCTION_HOLD`、`stage37_closed = false`、ゲート M3-T11-GATE-001 は OPEN のまま。
- **kernel対応**：K16-C3-TERMINAL-P-OVER-M3（凍結文書に明記）。目標は P(B)/M3(B) → 0（P は完全直方体の数、M3 は Euler brick の数、いずれも primitive、height ≤ B）。
- **到達点**：現在項目は A47（229HI-A47）。A47 の scoped 結果（7-full な Wminus と小さい multiplier の部分パケット限定）は記録済みだが、一般の source がその部分パケットへ強制されることは未確立で、指数の全体的改善なし。保持結果（scoped）：P(B) ≪ B^{1/2+ε}、M3(B) ≥ (27/(40π²)+o(1))·B^{1/3}、Saunderson family に完全直方体なし、Lemma L（監査 PASS）。未証明：original HIGH-Wminus の occupied count が o(B^{1/3}) であること、`p_over_M3_limit_proved = false`、`GLOBAL_COUNTING_CREDIT = 0`。
- **再開条件・残義務**：Restart rule：(1) 外部定理による P(B) ≪ B^{1/2−δ}、または (2) 次数4の Euler-brick family と Stage14 の B^{o(1)} 損失を取り除く方法、のいずれか。A47/Wminus への forcing 等は再開禁止事項として明記。
- **根拠**：`stages/stage37/STAGE37-FROZEN-20261112.md`（2026-11-12）、`stages/stage37/MAIN-STATE.json`（as_of 2026-10-12、synchronized_on 2026-11-10）。

## stage38 — CLOSED_FOR_NOW（2026-10-14）

- **状態**：`DRIVE-STATUS.md` の状態ブロック原文：`STAGE38=CLOSED_FOR_NOW`（2026-10-14、stage-level management decision）、`STAGE38_L1=CLOSED`（2026-10-13、Cassels–Tate pairing A–G target に対して）、`STAGE38_L2=EXTERNAL_REVIEWED_RESULTS`、`STAGE38_L3=FROZEN_UNREVIEWED_CANDIDATES`（1G–1T、未査読候補として Stage36 の 36R プログラムへ移管）、`R29_CAMP2_CLOSED=false`、`PERFECT_CUBOID_CONCLUSION=NONE`。本体は Google Drive 側にあり、GitHub ディレクトリは non-promoting mirror と明記。
- **kernel対応**：**記録なし**（Stage38 自身の文書に kernel 名の記載なし。現れるのは関連先としての R29-CAMP2 のみで、「This does not close Stage36 or R29-CAMP2」という関係記述。stage29 側の照合ファイルにも対応付けなし）。
- **到達点**：L1 は 2026-10-13 に CLOSED、Stage38 全体は 2026-10-14 に CLOSED_FOR_NOW。GitHub 側アーカイブは 2026-11-10 の Drive source inventory で83ファイル。
- **再開条件・残義務**：明示の再開条件は**記録なし**。禁止事項のみ明記：L1 を自動的に revive しない、L3 候補を discard しない、条件付き結果を無条件として扱わない、Stage38 の closure から receiver/endpoint credit を推論しない。
- **根拠**：`stages/stage38/DRIVE-STATUS.md`（状態日付 2026-10-13 / 2026-10-14）。

## stageA1 — CLOSED（上流 source の訂正による無効化）

- **状態**：`controller.json` の `status = CLOSED_INVALID_UPSTREAM_SOURCE_CORRECTION`、`next_stage = StageA2`。
- **kernel対応**：**記録なし**（Stage29 kernel との対応付けの記載なし）。`README.md` は「experimental side line, intentionally separate from the Stage27/StructureRadar proof line」と自称。対象は anchored dimension-3 Hilbert-cube problem in the squares、種は Bremner–Elsholtz–Ulas, arXiv:2604.05459 (2026)。
- **到達点**：閉鎖理由（原文）：「A1-3 audit incorrectly replaced the published equation-(6) coefficient -18 by -8; A1-3 through A1-14 therefore do not attach to the published family.」A1-3〜A1-14 の結果は補助的な −8 曲線に対してのみ内部的に有効で、published family へは適用不可。StageA1 の結果は任意の完全直方体の非存在を含意しない（firewall 明記）。
- **再開条件・残義務**：StageA1 自体の再開条件は**記録なし**（StageA2 へ引き継ぎ）。StageA2 開始要件として、source PDF の係数 −18 の直接検証、equation (6) の独立転記等が残された。
- **根拠**：`stages/stageA1/controller.json`（日付明記なし）、`stages/stageA1/A1-CLOSE-SOURCE-CORRECTION/result.md`、`stages/stageA1/README.md`。

## stageA2 — CLOSED

- **状態**：`final.md` の `STATUS=CLOSED_PUBLISHED_MINUS18_FAMILY_EXCLUSION`、`controller.json` の `status` も同値、`next = TERMINAL_CLOSED`、close audit は PASS。
- **kernel対応**：**記録なし**。対象は Bremner–Elsholtz–Ulas の published equation (6)、係数 −18 の anchor family（StageA1 の −8 誤りに対するやり直し線）。stage34 の replacement route はこの StageA2 の逐次因子降下を部品として使っている（stage34 側文書の記録）。
- **到達点**：`PUBLISHED_EQUATION6_ANCHOR_NONDEGENERATE_POINTS=0`、`FAMILY_SPECIFIC_EXCLUSION_COMPLETE=true`。一方 `GENERAL_COVERAGE_PROVED=false`、`PERFECT_CUBOID_FOUND=false`、`ARBITRARY_PERFECT_CUBOID_NONEXISTENCE_PROVED=false`。完了単位は A2-3、A2-4、A2-5、A2-CLOSE（監査はいずれも PASS 系）。証明の到達点：曲線 E18 の有理点は全て無限遠点か除外壁に落ちるため、published anchor の非退化有理点は0。
- **再開条件・残義務**：`controller.json` の `next_attack` 原文：「StageA2 is closed. Do not continue this family line unless explicitly reopened; preserve the family-specific firewall.」
- **根拠**：`stages/stageA2/final.md`（暦日付の明記なし）、`stages/stageA2/controller.json`。

---

## stage32-ex1 — COMPLETED_AUDITED_HANDOFF（retained へ格下げ済み）

- **状態**：`MAIN-STATE.json`（schema V20 POST1728）の `current.status = COMPLETED_AUDITED_HANDOFF`、`current.next_route = NONE_WITHOUT_EXPLICIT_REENTRY`、`frontier.active_research = false`、`credit.level = FULL_TARGET_CLOSURE_AUDITED_AND_MAIN_HANDOFF_CONSUMED`。ただし `credit.Q602_excluded = false`、`O210_excluded = false`、`stage32_closed = false`。`MAIN-START-HERE.md` は現行の位置づけを格下げし、EX1 は retained provenance/evidence で「not an ordinary Stage32 operator entrypoint」、再開は明示的な Stage32 MAIN assignment 経由のみ、としている。ロードマップ冒頭の `ACTIVE` 表記は格下げ前のもので、新しい方を採る。
- **kernel対応**：stage29 の K16 kernel 名の記載は**記録なし**（文書中の "kernel" は数学対象の意味）。対象は Picard class V6、claim `S32.EX1.ALL_V6_GENUS1_CARRIERS_EXCLUDED_CANDIDATE.V2`（authority AUDITED）。
- **到達点**：固定目標（integral irreducible、geometric genus 1、class V6）について全 carrier 排除が監査済み terminal として確定し、MAIN への昇格 adapter まで監査済みで handoff 消費済み（terminal review_id 5147627146、promotion review_id 5147810198、merged PR 1728）。
- **再開条件・残義務**：明示的な新ターゲットか re-entry contract が作られない限り EX1 carrier research を続けないこと。それ以外の未完義務は記録なし。
- **根拠**：`stages/stage32-ex1/MAIN-STATE.json`（V20）、`stages/stage32-ex1/MAIN-START-HERE.md`。時点は PR／schema 表記による（暦日付の記載なし。以下 ex 系は同様）。

## stage32-ex2 — DOMINATED（独自 credit なし）

- **状態**：`MAIN-STATE.json`（schema V2 POST1728_DOMINATED）の `current.status = DOMINATED_BY_AUDITED_V6_NONEXISTENCE`、`current.next_route = NONE_WITHOUT_EXPLICIT_REENTRY`、`frontier.active_research = false`、`credit.level = NO_INDEPENDENT_EX2_TERMINAL_CREDIT_DOMINATED_BY_AUDITED_MAIN_RESULT`、EX2 terminal audit は NOT_PERFORMED。ロードマップ冒頭の `ACTIVE ... BOOTSTRAP` 表記は POST1728 以前のもので、新しい方を採る。
- **kernel対応**：**記録なし**。支配側 claim は ex1 と同じ `S32.V6.NO_INTEGRAL_IRREDUCIBLE_GENUS1_MEMBER.V2`（AUDITED、PR 1728）。
- **到達点**：EX2 独自の到達点はない。genus-1 V6 population は MAIN 側で監査済みに空であるため EX2 の研究は load-bearing ではなく、member-reconstruction 作業は independent provenance としてのみ保持。支配を EX2 独自証明と誤報しないこと（firewall 明記）。
- **再開条件・残義務**：再開には、監査済み V6 negative population に既に含まれていない新ターゲットが必要。それ以外は記録なし。
- **根拠**：`stages/stage32-ex2/MAIN-STATE.json`（V2）、`stages/stage32-ex2/MAIN-START-HERE.md`。

## stage32-ex3 — BOOTSTRAP／candidate 止まり（一次記録間で矛盾あり）

- **状態**：`MAIN-STATE.json`（schema V1_BOOTSTRAP）の `current.status = BOOTSTRAP_ROADMAP_READY_UNAUDITED`、`credit.level = BOOTSTRAP_NO_MATHEMATICAL_CREDIT`、`audit.status = NOT_READY_BOOTSTRAP_ONLY`。一方、同ディレクトリの後段 candidate 群はこれより進んだ表記を持つ：EX3-09 は `RETAINED_PROVISIONAL_TERMINAL_CANDIDATE_CLAIM_SYNC_PENDING_UNAUDITED`（candidate であって audited ではない）、adapter V3 と MAIN claim V3（`S32.O210.EXCLUSION.V3`）も unaudited／narrow reaudit pending。ただし candidate 内の proof_binding は PR 1714 の監査 PASS receipt を引用しており、MAIN-STATE の BOOTSTRAP 表記と食い違う。**一次記録同士が矛盾するため、ここでは断定せず両方を併記する**。少なくとも MAIN 側 claim V3 が再監査待ちで未監査であることは複数文書で一致。
- **kernel対応**：**記録なし**。固定目標は row g1-d186、class V6、O=210、qprime=4、Q=602。
- **到達点**：EX3-04h の自己完結 trace 矛盾（graph 側の trace 0 に対し Q602 spectrum が Tr=4 mod 8 を要求）により、O210 cover geometry 排除の terminal candidate（EX3-09）が組み立て済み。後段の casework は実行したのではなく、この矛盾に dominated として処理されたと明記。
- **再開条件・残義務**：claim sync、EX3-09 の hostile audit、adapter の監査、MAIN claim V3 の narrow reaudit が未完。MAIN 昇格には explicit adapter＋hostile audit が必要。
- **根拠**：`stages/stage32-ex3/MAIN-STATE.json`（V1）、`stages/stage32-ex3/ex3-09-o210-cover-geometry-exclusion-candidate.json`、`stages/stage32-ex3/ex3-10-main-o210-promotion-adapter-candidate-v3.json`、`stages/stage32-ex3/main-o210-exclusion-v3-candidate.json`。

## stage32-ex4 — FULL_TARGET_CLOSURE_AUDITED（範囲限定の negative terminal）

- **状態**：`MAIN-STATE.json`（schema V3 AUDITED_TERMINAL）の `current.status = FULL_TARGET_CLOSURE_AUDITED`、`terminal_outcome = FIXED_SOURCE_PACKAGE_CANNOT_SELECT_ABSOLUTE_W_LINE`。ただし適用範囲は凍結した source package（EX4-00〜05D）に限定され、全体の不可能性ではない（firewall：`bounded_source_package_obstruction_promoted_to_global_impossibility = false`）。`stage32_main_credit = false`、`theorem_credit = false`。
- **kernel対応**：**記録なし**。retained terminal claim は `S32.EX4.FIXED_SOURCE_PACKAGE_AMBIGUITY_TERMINAL.V2`（AUDITED）。
- **到達点**：凍結 package では absolute な W line と Q602 residue を選択できないことが監査済みで確定（projective pair classes 24、line counts は L1/L2/L3 に各8と均等）。同定できたのではなく**同定不能が結論**である点に注意。監査：candidate PR 1713、review PASS、authority transition PR 1719。
- **再開条件・残義務**：再開には、直接の座標データ／exact product element binding／branch-labelled な marking のいずれか新しい marked data が必要。新データなしに凍結 package を再検索しないこと。MAIN 昇格 adapter は未作成。
- **根拠**：`stages/stage32-ex4/MAIN-STATE.json`（V3）、`stages/stage32-ex4/ex4-11-hostile-audit-pass-receipt.json`。

## stage32-ex5 — 進行中（live_current が旧 current を supersede）

- **状態**：`MAIN-STATE.json`（schema V5 POST_1765_MERGE）内に旧 `current`（`BC2_24_RETAINED_POST_MERGE_READY_FOR_BC2_25_PREFLIGHT`）と、それを明示的に上書きする `live_current` が同居する。live 側では Stage32 MAIN の primary incomplete は 32-02（effectivity survivor disposal）へ移り、`full178_numerical_census_complete = true`、EX5 の役割は Picard64 node-support の producer/refinement 専任、active leaf は EFF-AFFINE01 の exact checker preflight、`effectivity_credit = false`、`main_credit = false`。矛盾する場合は live_current を採る（文書自身がそう指定）。なお MAIN-STATE が参照する `MAIN-START-HERE.md` 等はこのスナップショットの ex5 直下に存在しない（参照先欠落として記録する）。
- **kernel対応**：**ex 系で唯一、明示対応の記録あり**。`ex5-00-source-lock-target-contract.json` の `kernel.id = K16-C2-LOWGENUS-PICARD-PRODUCTION`、親ルート G10-LOWGENUS-PICARD、receiver R29-LG2 / R29-LG2-EFF / R29-LG2-MB、`endpoint_decisive_alone = false`。stage29 台帳の同名 kernel と一致。
- **到達点**：Cycle 1 は監査済み terminal（凍結 breadth package は qualified route なしに枯渇、PR 1710、review PASS。範囲は凍結 package 限定で global no-route theorem ではない）。Cycle 2（BC2、FULL178 Picard64 node-support interface）は retained exact UNSAT progress が rank [0,797] まで。BC2-24 時点で retained UNKNOWN 19件＋unretained UNKNOWN 172件が残る（旧部時点の記録）。`stage32_main_credit = false` のまま。
- **再開条件・残義務**：live_current 下では EX5 は MAIN の EFF-CFRR01 pilot を所有・実行せず、独立した exact affine-lattice checker の preflight が役割。旧部の next step BC2_25 は live では historical 扱い。heavy scaleout は未承認、MAIN 昇格・N350 登録も未承認。
- **根拠**：`stages/stage32-ex5/MAIN-STATE.json`（V5＋live_current 節）、`stages/stage32-ex5/ex5-00-source-lock-target-contract.json`、`stages/stage32-ex5/ex5-12-hostile-audit-pass-receipt.json`。

## stage32-ex6 — STOPPED_PENDING_NEW_ENDPOINT_INPUT

- **状態**：`MAIN-STATE.json`（schema V1 CLAIM_DAG_ENROLLMENT）の `current.status = STOPPED_PENDING_NEW_ENDPOINT_INPUT`、`current_outcome = O266_ENDPOINT_NOT_CLOSED`、`o266_endpoint_excluded = false`、credit は全項目 false。`MAIN-START-HERE.md` は ex1 と同様の retained 格下げ表記で、再開は「genuinely new endpoint input を伴う明示的な Stage32 MAIN assignment」経由のみ。
- **kernel対応**：**記録なし**。固定目標は row g1-d186、class V6、O=266、attack direction は REVERSE_UPPER_ENDPOINT。系譜：research PR 1697、bounded hostile reaudit は PASS_EXCLUDING_FRESHNESS、management enrollment PR 1708。
- **到達点**：O266 endpoint profile は**排除されていない**（`endpoint_profile_feasible = true`）。保持された bounded results：rank4 degree 113、その ramification deficit 101、FSM16 minimal branch lower bound 186、weighted node pole debt minimum 1488（per k）等。`independent_closing_upper_bound_available = false`。endpoint saturation を矛盾に昇格させていない、O266 の結果を O264 以下へ descend させていない（firewall 明記）。
- **再開条件・残義務**：新しい member-level landing/jet 情報、より強い同時二因子制約、独立な correspondence/conductor 不等式、独立な上界による障害、のいずれかが必要。それ以外での再開・O264 への降下は認められていない。
- **根拠**：`stages/stage32-ex6/MAIN-STATE.json`（V1）、`stages/stage32-ex6/MAIN-START-HERE.md`、`stages/stage32-ex6/post1697-o266-endpoint-contract.json`。

---

## 横断メモ

- **凍結組（2026-11-12、ユーザー決定）**：stage33、stage35-ex、stage36、stage37 の4件は同日に凍結された。いずれも凍結文書が「STATE, ledger and credit flags are unchanged」と明記しており、`MAIN-STATE.json` の status は凍結前の値のまま残っている。本別冊では日付の新しい凍結文書（stage35-ex はさらに 2026-11-21 の状態サマリ）を採って状態を記載した。
- **閉鎖組**：stage30、stage31、stage34、stageA1、stageA2 は CLOSED／COMPLETE。ただし stage30・stage31・stage34 とも親ルート（Q11-MODULAR、J12-PARAMETRIC）は AMBER／OPEN のまま未閉鎖で、`PERFECT_CUBOID_CONCLUSION=NONE`（存在・非存在の主張なし）が各文書に明記されている。
- **kernel 数の推移（各ステージ自身の文書の表記）**：stage29 終了時 13 active（Class-2：4、Class-3：9）→ stage30 後 12（3/9）→ stage31 後 11（2/9）→ stage34 後 12（4/8）。stage34 後の総数が単調でないのは、stage34 側文書が自ステージ起点の変化として記録しているためであり、本別冊では一次文書の数値をそのまま並べ、再計算・調整はしていない。
- **ex 系の credit の扱い**：全 ex ステージの `MAIN-STATE.json` が `state_itself_grants_mathematical_credit: false` を明記する。監査済み（audited）と言えるのは ex1（terminal＋MAIN adapter、PR 1728）、ex4（範囲限定の negative terminal、PR 1713）、ex5 の Cycle 1 と early BC2 checkpoint（PR 1710／1726）。ex3 の O210 排除は candidate 止まり（一次記録間の矛盾を併記済み）。ex2 は独自 credit なし。ex6 は未閉鎖で停止中。
- **記録が無かった項目**：stage38・stageA1・stageA2・stage32-ex1〜ex4・ex6 における stage29 kernel との対応付け（各節に明記）。stage38 の明示的な再開条件。stageA1 自体の再開条件。
- **本別冊の対象外**：stage32 本体（K16-C2-LOWGENUS-PICARD-PRODUCTION の主実行。ex5 が同 kernel の支援レーン）。stage32 本体の最新状況は、ローカル側の作業記録（本スナップショット未反映分を含む）に基づく別の棚卸しが必要である。
