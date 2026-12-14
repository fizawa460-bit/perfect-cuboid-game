# PENCIL-TALLY-D18 — 次数18（unibranch scope）ペンシル段の最終 tally と未確定分の処分仕様

実施日：2026-12-05
範囲：一次記録と実物からの数え直し、および処分仕様の特定。新規 Singular ジョブの実行はしていない（fix0・cg 以降の実行は別タスク）。
土台：D18-REMAINING.md §2、gate-d16/GATE2-REPORT.md と gate-d16/disposal/ の成果物（tally_repro.py、原本生成器群、凍結 RESULT.json）。
実物：自宅PC `claudework/stage32_research/stoll/p18` を読み取りコピーし（13,455 ファイル、全件展開を確認）、全数字をコピー実物から数え直した。作業コピーは `pencil-tally-d18/p18/`、集計スクリプトは `pencil-tally-d18/tally_p18.py`、集計結果は `pencil-tally-d18/TALLY-P18.json`。
見通しの数字（d18 の下流段の分岐件数の予測など）は書いていない。d16 の実数は「型」として併記するが、d18 の未実施段の件数は、実物から数えられるものだけを書く。

---

## 1. d16 のペンシル tally の構造（GATE2 で確定した形）

対象は d16-all-classes の h⁰=2 新規 118 件（固定成分 21 ＋ ペンシル 97）。凍結 RESULT.json の会計は、主鎖（メンバー処分）と監査補助鎖からなる。生成器は全て `p16all/` に収蔵され、GATE2 で再生成・再実行まで検証済み。

### 1.1 主鎖

| 段 | 生成器 | 入力 | 閉鎖／判定条件 | d16 実数 |
|---|---|---|---|---|
| 母集団の振り分け | prep_all.py | h0pos 一覧の h⁰=2 行 | fixfilt 規則（成分を1つ足しても h⁰=2 のままなら固定成分あり）→ fixed.json、それ以外は plan.json（分解の列・p_a・always_hidden） | 118 = 固定 21 ＋ ペンシル 97（分解数 {1: 8, 2: 89}、p_a 分布は RESULT 側に無し） |
| fix0 | mkfix0.py | fixed.json ＋ h0pos 行の (m, h, D) ＋ fasth0/precompute_v2.sing | Q(ζ₈) 上の厳密 h⁰ で D と D+Γ を比べ、`fixed-in-char0 1` なら標数0でも固定成分 | 21 ジョブ、全て fixed-in-char0 1 |
| critical | prep_all.py が c_<i>_<t>.sing を生成（tail は crit_tail_v6） | plan の各分解 | tail v6 の OPEN 検査は stage2m 側で判定 | 184 ジョブ |
| Möbius | mkmob.py | 分解2件以上のペンシル | MOBCOUNT = 1（一意な Möbius 写像） | 87 ジョブ |
| stage2m | stage2m.py | c 出力 ＋ m 出力 | 全分解の OPEN 検査を通過し、ファイバ類の照合で「summed length ≥ p_a − 1」の類だけメンバージョブ化（u=∞ の類は常時対象） | 97 件全て status ok |
| sx（メンバー） | stage2m.py が sx_<i>_<k>.sing を生成 | ファイバ類 | 出力の最終 FASTGENUS ≥ 2 で閉鎖。MEMBER-REDUCIBLE（残余次数 < 期待次数）は未閉鎖側 | 305 ジョブ：fast ≥2 が 153、残り 152 |
| cg（成分種数） | mkcg.py | sx 出力で FASTGENUS が無いか < 2 のもの全件。sx スクリプトを `if (mult(Bp) < ` で切り、成分種数和の計算（minAssGTZ＋normal.lib）を付ける | GENUS-SUM ≥ 2 で閉鎖（Lemma G） | 152 ジョブ：Σg ≥2 が 83、Σg ≤1 が 65、無結果（タイムアウト）4 |
| NC（正規交差検査） | mknc.py | cg で Σg ≤1 の cg スクリプト | NC-OK で閉鎖 | 65 ジョブ：OK 36、BAD 29（BAD 内訳分布 {2:6, 3:2, 4:11, 5:6, 6:2, 9:1, 10:1}） |
| T7（アナライザ） | mkt7.py（要 sxmap.json。stage2m_map.py が生成） | NC-BAD のメンバー | アナライザ判定 OK、または SIGMAG ≥ 2（Lemma G） | 29 ジョブ：OK 28、Lemma G 1 |
| lg_sx（fast Lemma G） | mklg.py | cg が無結果だった sx ジョブ（ジョブ名は生成器に直書き） | 既知曲線を除去した剰余が LG-REMAINDER-INTEGRAL かつ bound ≥ 2 で閉鎖 | 4 ジョブ、全て bound 5 で閉鎖 |

主鎖の会計（RESULT.json の形）：305 = fast 153 ＋ Lemma G 87（= cg Σg≥2 の 83 ＋ lg_sx 4）＋ NC-OK 36 ＋ アナライザ OK 28 ＋ アナライザ Lemma G 1。open 0。

注：MEMBER-REDUCIBLE は sx 段では閉鎖扱いにならない。d16 の sx 出力の内訳を今回数え直すと fast≥2 153／fast≤1 94／reducible 58 で、152 = 94 ＋ 58 の全件が cg に進んでいる（mkcg.py の選択条件がそのように作られている）。

### 1.2 監査補助鎖（RESULT.json の audit_round1_answers と GATE2 の105項目に含まれる）

| 鎖 | 生成器 | 起点 | d16 実数 |
|---|---|---|---|
| rf（除去されたファイバ全体のメンバー） | audit_r1_steps.py の rf | c 出力の `critical curve fibre (removed whole): u±n` 行1件ごとに1ジョブ（成分種数和を内蔵） | 81 ジョブ：Lemma G 23／low 58 → rfnc（mknc_rf.py）：OK 38／BAD 20 → rft7：OK 20 |
| hidden（h） | hidden_check.py | ペンシルごとに1ジョブ。HIDDEN-EMPTY／NONEMPTY | 97 ジョブ：empty 44／nonempty 53 |
| hp（隠れ点） | hidden_pts.py | HIDDEN-NONEMPTY のペンシル | 53 ジョブ：special factor 合計 105、全て dim −1／dim 0 |
| base points（bp） | basepts.py | ペンシルごとに1ジョブ | 97 ジョブ：none 73／all simple 24 |
| nodes（n） | node_jobs.py（要 pencil_profile.json） | ノード k で m_k = x·E_k ≥ 2 の (ペンシル, ノード) ごとに2チャート | ノード実例 281 件 → 562 ジョブ、NODE-OPEN 4 |
| nt（直接版） | mknt.py | n 出力が `NODE-OPEN: ramification not finite` のもの | 4 ジョブ、全て special factor tt+329 |
| stage2b（sb） | stage2b.py | n／hp 出力の special factor と、各対象ペンシルの F1 メンバー（u=∞）。k 本の共役の和集合メンバーに fast tail（g ≥ ⌈(B + k − 1)/k⌉） | 606 ジョブ。経路：direct 509（全て g≥2）／sbw 12／lgs 85 |
| sbw | audit_r1_steps.py の sbw | sb のファクタ次数 ≥2 のもの（F_p(w) 上の1メンバーとして計算） | 12 ジョブ、全て fast ≥2 |
| lgs | audit_r1_steps.py の lgs | sb で閉じなかったもの | 85 ジョブ：integral 30（閉鎖）／only-known 55 → sbnc：OK 20／BAD 35 → sbt7：OK 26／Lemma G 9 |
| stage2b 会計 | | | 509 ＋ 12 ＋ 30 ＋ 20 ＋ 26 ＋ 9 = 606、open 0 |
| scan（非被約走査） | scan.py（Python、fasth0v2） | 固定成分のない全ペンシル × 全成分 k=1..140 について h⁰_p(D + 2Γ_k) | エントリ：h⁰=1 が 207、cap が 234、families 0 |
| nr | gennr.py | scan の各エントリ（h⁰≥2 は families 側） | 441 ジョブ：NOMEMBER 232／Lemma G 50／アナライザ OK 159 |
| c0 | audit_r1_steps.py の c0 | scan の全エントリ | 441 ジョブ、全て C0 = D_k（cap=0 が 207／cap=1 が 234） |
| idc（成分同定） | audit_r1_steps.py の idc | cg_sx／rf で GENUS-SUM < 2 の出力と、END のある nr 出力全件 | 332 ジョブ：ALL-KNOWN 299／HAS-UNKNOWN 33（全て nr メンバー、SIGMAG 分布 {3:20, 4:6, 5:7}、Lemma G で閉鎖） |
| EXG（一般メンバー照合） | （監査 (f) 挿入） | T7 系と nrchk | t7 系 84／nrchk 159、全て EXG-CHECK OK |

### 1.3 gx の位置づけ（d16 の記録）

- **d16all のペンシル主鎖に gx は存在しない**（0 ジョブ）。fast≤1 のメンバー 94 件は cg→NC→T7→lg_sx の鎖で open 0 に閉じた。
- gx が実在するのは2箇所だけ。(a) d16all の h⁰=1 層：fast bound≤1 の 4 件中 3 件（t_1967／t_2090／t_2091）に gx_t_* ジョブ（平面モデルの厳密種数、いずれも 3 で閉鎖。残り1件 t_21 は g3＝normal.lib の厳密種数 3）。(b) 旧 p16 ラン：クラス 28761 の OPEN-lowg メンバー 3 件（sx_28761_0_0／2_0／4_0）に gx ジョブ、いずれも EXACT GEOMETRIC GENUS 2 で閉鎖。旧 p16 には cg 段自体が無い（gx は cg 鎖の代替として使われた世代の道具）。
- gx ジョブの実体（旧 p16 の sx／gx スクリプト差分で確定）：メンバーの sx スクリプトの末尾（fast tail の直後）に次の2行を足したもの。
  ```
  list FF = factorize(f); "plane factors (F_p):", size(FF[1]) - 1, " degrees", deg(FF[1][size(FF[1])]);
  int GG = genus(ideal(f)); "EXACT GEOMETRIC GENUS (char p, plane model):", GG;
  ```
  ここで f は tail_fast_v2 が作る双有理平面モデルの多項式。出力マーカーは `EXACT GEOMETRIC GENUS (char p, plane model): g` で、g ≥ 2 なら閉鎖。

---

## 2. d18 tally 本体（p18 実物からの数え直し）

母集団：judge の h⁰=2 は 4,784 件 → μ フィルタ後 3,595 件 → odd-contact フィルタ後 **1,673 件**（D18-REMAINING §4）。この 1,673 件が prep_all.py の入力（`fasth0/j18_glpk.txt` の行を `mu1820/pf18.txt` で選んだもの。p18/prep_all.py の docstring と実コードで確認）。

### 2.1 振り分けと生産段（完走済み）

| 段 | d18 実数（数え直し） | 備考 |
|---|---|---|
| fixed.json | **371 組**（[行番号, 成分]） | 相異なる 371 行（1行1組）。→ §4 |
| plan.json | **1,302 ペンシル** | 分解数 {1: 111, 2: 1,191}、p_a {11: 20, 12: 239, 13: 1,043}、always_hidden は全ペンシル空（d16 と同じ）、nodes2（max_k x·E_k ≥ 2）なペンシル 496 |
| critical（c） | jobs.txt **2,493** ＋ redo 22（jobs_redo.txt、出力は差し替え済みで c_*.out は 2,493 件） | tail v6 |
| Möbius（m） | mobjobs.txt **1,191** ＋ redo 11（m_*.out は 1,191 件） | 分解2件のペンシル数 1,191 と一致 |
| stage2m | **1,302 件全て status ok** | ファイバ類の総数 11,036、メンバージョブ化した類（need）合計 **3,005**。need のペンシル別分布 {0: 32, 1: 275, 2: 465, 3: 353, 4: 146, 5: 29, 6: 2} |
| sx | sxjobs.txt **3,005**、.out 3,005 件全て現存し全てに time 行あり（欠け・途中死なし） | 下記 2.2 |

stage2m で need = 0 の **32 ペンシル**は、メンバージョブ自体が不要（全ファイバ類が summed length < p_a − 1）と stage2m が判定したもので、この段で閉じている。

### 2.2 sx メンバーの分類（3,005 件、全件数え直し）

分類規則は d16 の tally（tally_repro.py の fastgenus 抽出＝最終 FASTGENUS）と同一。

| 分類 | 件数 | 状態 |
|---|---|---|
| FASTGENUS ≥ 2 | **1,202** | sx 段で閉鎖 |
| MEMBER-REDUCIBLE（D-曲線を含む） | **1,089** | 未閉鎖。cg 行き |
| FASTGENUS ≤ 1 | **714** | 未閉鎖。cg 行き。→ §3 |

3分類以外の出力（MEMBER-NOT-CURVE、FAST: で打ち切り、time 行なし）は **0 件**。ペンシル単位では：メンバージョブを持つ 1,270 ペンシルのうち、全メンバーが fast≥2 で閉じたのは 96 ペンシル、cg 行きメンバーを1つ以上持つのは **1,174 ペンシル**（reducible を持つ 842、fast≤1 を持つ 629、重なりあり）。

### 2.3 主鎖の残り（未実施）

| 段 | 状態 | 必要ジョブ数（実物から数えられる分） |
|---|---|---|
| fix0（371 件） | 未実施 | **371 ジョブ** → §4 |
| cg | 未実施（p18 に cg ファイル無し） | **1,803 ジョブ**（= reducible 1,089 ＋ fast≤1 714。§3） |
| NC | 未実施 | cg で GENUS-SUM ≤ 1 になった件数だけ（実行後に決まる） |
| T7 | 未実施（sxmap.json も p18 に無い） | NC-BAD の件数だけ |
| lg_sx | 未実施 | cg が無結果になった件数だけ |

### 2.4 監査補助鎖の状態（未実施。数えられる分だけ件数を書く）

| 鎖 | 状態 | d18 の必要ジョブ数 |
|---|---|---|
| rf | 未生成 | **628 ジョブ**（最終 c_*.out 内の `critical curve fibre (removed whole)` 行を全件数えた。d16 は 81） |
| hidden（h） | 未生成 | **1,302 ジョブ**（ペンシルごとに1） |
| hp | 未生成 | h の結果（NONEMPTY の件数）で決まる |
| base points（bp） | 未生成 | **1,302 ジョブ**（ペンシルごとに1） |
| nodes（n） | 未生成 | **1,112 ジョブ**。根拠：pencil_profile の d18 版を実物から計算した（下記） |
| nt | 未生成 | n の結果で決まる |
| stage2b（sb）以降 | 未生成 | n／hp の出力が起点のため現時点では数えられない |
| scan | 未実施 | Python 段。入力は h⁰=2 生存 1,673 行（固定 371 を除く 1,302 ペンシル × 成分 140）。出力エントリ数が nr／c0 のジョブ数になる（d16 は 207 ＋ 234 = 441） |
| nr／c0／idc／EXG | 未生成 | scan と cg／rf の結果で決まる |

nodes の内訳：`x18_ord.txt`（自宅PC /root、1,391,809 行）の x ベクトルと script_v2 の Pn 行列で pe = Pn·x を計算し（prep_all.py と同じ計算）、ノードラベル 93..140 について m_k = x·E_k ≥ 2 の実例を数えた。結果は `pencil-tally-d18/pencil_profile_d18.json` に保存：対象ペンシル 1,302 のうち mmax ≥ 2 は **496**（plan.json の nodes2 フラグ 496 と一致＝計算方法の照合済み）、ノード実例は合計 **556** 件（ペンシル別 {0: 806, 1: 436, 2: 60}、mmax 分布 {1: 806, 2: 493, 3: 3}）→ 2 チャートで **1,112 ジョブ**（d16 は実例 281 → 562 ジョブ）。

---

## 3. FASTGENUS ≤ 1 の 714 件：処分に必要なものの仕様

### 3.1 714 件の内訳（実物から数え直し）

- FASTGENUS 値の分布：{−14: 18, −13: 48, −12: 21, −11: 24, −10: 32, −9: 43, −8: 58, −7: 72, −6: 45, −5: 48, −4: 56, −3: 51, −2: 36, −1: 40, 0: 58, 1: 64}（合計 714）。
- 全件が **factor degree 1**（ファイバ値が F_p 有理。拡大体上のメンバーは0件）。
- 全件が残余次数 = 期待次数 18・dim 2（heavy member 行で確認）。つまり全件とも D-曲線を取り除いた後の剰余がメンバー全体と一致する、幾何的に既約なメンバー（平面モデルが双有理に存在し、fast tail が完走している）。
- 所在：629 ペンシルに分布（1件のペンシル 545、2件 83、3件 1）。ペンシルの p_a 別では {11: 16, 12: 167, 13: 531}。

### 3.2 必要な段（d16all の流儀、そのままの順序）

1. **cg ジョブ 714 件**（必須の次段）。
   - 生成器：`p16all/mkcg.py`（パス p16all → p18 に差し替え）。入力：対象 sx ジョブの `p18/sx_<i>_<k>.sing` と `.out`（選択条件は出力側の FASTGENUS で、生成は .sing 側）。
   - 前提の確認済み事項：p18 の sx スクリプト 3,005 件**全て**に切り捨てマーカー `if (mult(Bp) < ` が存在する（数え直しで確認）。よって生成器は無変更で適用できる。
   - 714 件は reducible 1,089 件と合わせて **cg 合計 1,803 件**の一部として生成するのが d16 の形（選択条件は「FASTGENUS が無いか < 2」で両者を区別しない）。
   - 出力の判定：`GENUS-SUM g` が g ≥ 2 で閉鎖（Lemma G）。
2. **NC ジョブ**：cg で GENUS-SUM ≤ 1 のものについて、cg スクリプトから `p16all/mknc.py`（出力先フォルダのみ差し替え）で生成。入力は該当 cg .sing。NC-OK で閉鎖。件数は cg の実行後に決まる（d16 では cg 152 件中 65 件がこの段に進んだ、という型だけが記録としてある）。
3. **T7 ジョブ**：NC-BAD のものについて `p16all/mkt7.py` で生成。前提として **sxmap.json が必要**だが p18 には無い。`p16all/stage2m_map.py` を DIR=p18 で再実行して生成する（stage2m.py との差は sxmap.json の書き出しのみ。再実行は記録済み c／m 出力に対する Python 処理で、sx スクリプトは d16 の再生成検証では 304/305 がバイト一致した世代のもの。生成だけなら sx ファイルに触らず sxmap.json だけを取り出す形でもよい）。入力は他に `m16/tail.sing`（自宅PC stoll/m16 に現存する前提。GATE2 で使用実績あり）。
4. **lg_sx ジョブ**：cg が無結果（タイムアウト等）になったものについて、`p16all/mklg.py` の方式で生成。d16 では対象ジョブ名が生成器に直書きされていた（4 件）。入力：該当 sx .sing、既知曲線 92 本のイデアル定義 Q1..Q92（d16 では d16all の lg スクリプトから採取。Q 定義は曲面のデータで次数に依らない。d18 側に lg スクリプトが無いため、採取元は d16all 側の lg スクリプトか fasth0/precompute_v2.sing の CUR 定義のどちらかになる）、gfast/tail_fast_v2.sing と d16all/mklg.py の PRE 部。判定：LG-REMAINDER-INTEGRAL かつ bound ≥ 2 で閉鎖。

### 3.3 gx の要否

- **結論：d16all の流儀では gx は不要**。714 件の処分は上記 3.2 の鎖（cg → NC → T7 → lg_sx）で完結する設計であり、d16 では fast≤1 の 94 件がこの鎖で open 0 に閉じ、gx はペンシル段で1件も使われなかった。32R-85 の生産計画にある「未決定メンバーへの gx」という段名は、旧 p16 世代の言い方で、d16all で実際に組み上がった鎖は cg 系である。
- **gx が必要になる条件**：3.2 の鎖を全て経ても未決定のメンバーが残った場合に限り、そのメンバーへの追加手段として gx が仕様化できる。714 件は全件が fast tail 完走済み＝平面モデル f が存在するため、全件が gx の入力条件を満たす（factor degree も全件 1 で、メンバーは F_p 上に定義されている）。
- gx ジョブの仕様（必要な場合のみ生成する）：
  - 生成：対象 sx ジョブの `p18/sx_<i>_<k>.sing` の末尾（fast tail の直後、quit の前）に §1.3 の2行を挿入し、`gx_<i>_<k>` と名付ける。生成器として独立したスクリプトは d16 にも存在しない（旧 p16 でも都度の作成）。
  - 入力：sx .sing のみ（追加データ不要）。
  - 出力マーカー：`plane factors (F_p): n degrees d` と `EXACT GEOMETRIC GENUS (char p, plane model): g`。g ≥ 2 で閉鎖。
  - 実績：旧 p16 で 3 件試行し 3 件とも EXACT GENUS 2 で閉鎖（いずれも FASTGENUS bound は 1）。d16all h⁰=1 層の同種ジョブ（gx_t_*）は 3 件とも厳密種数 3 で閉鎖。
  - 注意：gx は標数 p の厳密種数であり、その使い方は d16 の監査で通った形（Lemma P 系の平面モデル種数）に限る。cg 鎖の代替として最初から 714 件全件に gx を回すのは d16 の流儀ではない。

---

## 4. 固定成分 371 件の fix0：対象範囲

### 4.1 対象（p18/fixed.json の実物）

- **371 組** [行番号 i, 成分 k]、行番号は全て相異なる（371 行 × 1 組）。
- 行番号 i は `fasth0/j18_glpk.txt` の行（0 始まり）であり、prep_all.py が pf18.txt で選んだ h⁰=2 生存行と同一の番号系。
- 成分 k の内訳：既知曲線（k ≤ 92）が **191 件**、ノード（k ≥ 93）が **180 件**。成分別の件数は集計済み（`TALLY-P18.json` の fixed.component_dist。最多は k=2 の 25 件、k=67 の 12 件、k=102／104 の各 11 件など）。
- 各行の (m, h, D) を j18_glpk.txt の実物で照合した（371 行全てを取り出して確認）：**全行 h = 2**、m の分布は {2: 168, 3: 203}。照合結果は `pencil-tally-d18/fixed_rows_mh.txt`。

### 4.2 生成器と入力（d16 の mkfix0.py をそのまま使う場合の差し替え）

| 項目 | d16（実施済み） | d18（仕様） |
|---|---|---|
| 生成器 | p16all/mkfix0.py | 同一スクリプト。パス p16all → p18 と、h0pos 入力の読み替えのみ |
| 固定リスト | p16all/fixed.json（21 組） | **p18/fixed.json（371 組）** |
| (m, h, D) の供給元 | /root/j16all_new_h0pos.txt の第3フィールド | **fasth0/j18_glpk.txt の行 i**（形式は「m h D辞書」で、行番号がそのまま i。d18 には j18all_new_h0pos.txt は存在しないことを確認済み） |
| 曲面データ | fasth0/precompute_v2.sing（NP 行、NODE 48 件、CUR 92 件の定義を正規表現で採取） | 同一ファイル（自宅PC stoll/fasth0 に現存を確認）。次数に依らない |
| 出力 | p16all/fix0/f_<i>.sing ＋ jobs.txt | p18/fix0/f_<i>.sing **371 件** ＋ jobs.txt |
| ジョブ内容 | 環 (0,z)、minpoly z⁴+1（Q(ζ₈)）上で D の厳密 h⁰ と、固定成分 Γ_k を1つ足した D+Γ_k の厳密 h⁰ を計算 | 同一（mm は行の m、成分の飽和は CUR／NODE 定義から構成） |
| 判定マーカー | `H0-CHAR0 D+<k> <hh> fixed-in-char0 <hh == h0D>` | 同一。hh == h0D（= 1）なら標数0でも成分 k が固定成分であることが確定し、その行はペンシル化せず処分済みになる |

- d16 の実績：21 ジョブ全て fixed-in-char0 1（GATE2 で再実行まで一致）。
- 注意1：`stoll/fix0/` に既にある 146 ジョブは旧世代の d16 用（生成器 mk.py の入力が d16 専用）で、本件とは別物（D18-REMAINING §2 の確定どおり）。d18 の fix0 は p16all/mkfix0.py 系で新規に生成する。
- 注意2：fix0 は標数0の計算で、ジョブの重さは行ごとに違う。371 件の実行自体は本書の範囲外（別タスク）。

---

## 5. d16 との構造対応（まとめ表）

| 段 | d16 実数 | d18 実数／状態 |
|---|---|---|
| 母集団（h⁰=2） | 新規 118（μ 後・odd フィルタ無し） | judge 4,784 → μ 後 3,595 → odd 後 1,673（unibranch scope） |
| 固定成分（fixfilt） | 21 | 371（fix0 未実施、§4） |
| ペンシル | 97 | 1,302（stage2m で 32 は need 0 として閉鎖） |
| critical ジョブ | 184 | 2,493 ＋ redo 22 |
| Möbius ジョブ | 87 | 1,191 ＋ redo 11 |
| stage2m | 97 全て ok | 1,302 全て ok、ファイバ類 11,036 |
| sx メンバー | 305 | 3,005 |
| sx fast ≥2（閉鎖） | 153 | 1,202 |
| sx reducible | 58 | 1,089 |
| sx fast ≤1 | 94 | 714 |
| cg | 152（Σg≥2: 83／≤1: 65／無結果: 4） | 未実施。必要 1,803 |
| NC | 65（OK 36／BAD 29） | 未実施（cg 結果待ち） |
| T7 | 29（OK 28／Lemma G 1） | 未実施（sxmap.json の生成から） |
| lg_sx | 4（全て閉鎖） | 未実施（cg 結果待ち） |
| gx（ペンシル段） | 0 | 不要（§3.3。残った場合の仕様のみ） |
| rf | 81 | 未生成。必要 628 |
| hidden h／hp | 97（empty 44／nonempty 53）／53 | 未生成。h は必要 1,302 |
| bp | 97（none 73／simple 24） | 未生成。必要 1,302 |
| nodes n／nt | 562（実例 281）／4 | 未生成。n は必要 1,112（実例 556） |
| stage2b 一式 | 606、open 0 | 未生成（n／hp 待ち） |
| scan／nr／c0 | 441 エントリ／441／441 | 未実施（Python 段から） |
| idc／EXG | 332（299／33）／84＋159 | 未生成 |

構造上の差異は母集団の作り方だけ（d16all は odd-contact フィルタ無しの全クラス、d18 は μ＋odd-contact 後の unibranch scope）で、prep_all.py 以降の段構成・生成器・判定条件は同一である（p16all/prep_all.py 自身が「p18/prep_all.py から派生」と明記し、p18/stage2m.py と p16all/stage2m.py の差は DEG=18／16 の1行だけであることを実物で確認した）。

---

## 6. 特定できなかったこと（推測で埋めていない）

1. cg 以降の分岐件数（NC／T7／lg_sx の各ジョブ数と、各段での閉鎖数）は、cg 1,803 件を実行するまで d18 では決まらない。d16 の分岐実数は型として §1 に書いたが、d18 の予測には使っていない。
2. hp／nt／sb 以降のジョブ数は上流（h／n）の出力が無いため現時点では数えられない。
3. scan の d18 エントリ数（nr／c0 のジョブ数）は scan.py の d18 実行後に決まる。本書では実行していない（入力と手順の特定まで）。
4. 714 件のうち何件が gx の対象になり得るかは、cg 鎖の結果次第であり、現時点では「全件が入力条件を満たす」までしか言えない。
