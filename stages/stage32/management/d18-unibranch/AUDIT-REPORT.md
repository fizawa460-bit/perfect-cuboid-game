# 次数18リーフ 読み監査報告（2026-12-13）

対象: `LEAF-D18.md`（2026-12-13確定、同日監査中に文面修正を反映）。
水準: 次数≤16（PR #1943、読み監査PASS）。事前機械照合は `AUDIT-CHECKS-D18.md`
（算術46件全件一致）。本報告は §8 の11項目の人の読みの判定である。
自宅PCは使っていない。リポジトリ書き込み・PRはしていない。

## 結論

**読み監査PASSとはまだ言えない。** 項目1, 3, 5–11 は PASS（文面修正を反映した
ものを含む）。残るのは2点:

- **項目2（判定不能→原本確認済み、橋なし）**: h⁰=1 containment 8,221件の
  閉鎖根拠（mod p containment から標数0への橋）は、2026-12-13夜に自宅PC原本
  （32R-82／83／85、`stoll/d18/prep_h1.py`、`fasth0/fasth0v2.py`）を読み取り
  確認した結果、**存在しない**。原本の主張は 32R-82「18,159 members contain
  a known curve, so they are reducible」と 32R-85「containment-closed reps …
  this closes h0 = 1」のみで、これは R2 監査で wrong direction（M1′）と
  確定した推論そのものである。d18 向けの lg／pic0／cgq 相当の追加処分記録も
  原本・ラボ双方に無い。解消には d16 と同型の追加処分（下記「項目2の詳細」
  追記）が要る。実行可否はユーザー判断。
- **項目4（要修正→文面反映済み、著者確認1点待ち）**: δ会計の前提
  λ_p ≥ δ_p と列挙完全性は依拠先を明記した。add-back スキーム長さが
  λ_p と同一量である点は記録上前提のままで、著者確認が残る。

32R-86項目2はユーザー決定（2026-12-13）により新規証明ではなく
監査済み E03 (1)＋E04 への明示的依拠で discharge した（リーフ App. A.3）。

## E03依拠の確認結果

- リーフ §1 が実際に使うのは E03 (1) r ≥ d − 4g + 4（＋r>0・r偶数）であり、
  per-projection bound r ≥ 2 max N_i − 4g + 4 はリーフのどの段でも使われて
  いない（App. K の証明も2射影を合算し per-projection 形を経由しない）。
- E03 (1) の言明と証明は PAPER-R2 Appendix K（Lemma K）にあり、d12–d16
  パッケージの読み監査PASS（round 5、2026-11-06、文面 should-fix 回答済み、
  CONTRACT.md BUILDS ON 行）。standing hypothesis（integral・非例外・d≥1）は
  Claim D18 の範囲（integral unibranch non-exceptional、d=18）と一致する。
  unibranch は r = odd(x) の計算にのみ使う。
- 閾値 odd(x) ≥ 19/23、μ ≥ 20/24 は E03 (1) 単独では出ず、E04等号除外
  （等号は次数2・4の80曲線のみ、executing audit PASS）＋r偶数で出る。
  リーフ §1 と App. A.3 にこの依拠範囲を明記した（従来文面は E03 (1) のみに
  帰していた不精密があった）。

## 項目別判定

| 項目 | 判定 | 要点 |
|---|---|---|
| 1 フィルタ適用範囲 | PASS | μ一般化は App. J の議論が d=18 でも成立（μ≥r、E03＋E04＋偶数）。odd-contact は unibranch でのみ r=odd(x)、multibranch で崩れる箇所と scope 明記が一致。文面修正反映済み |
| 2 h⁰=1鎖 | **判定不能** | 被覆会計・bound方向は PASS。containment 8,221件の橋が材料に無い（下記） |
| 3 確認法とゲート | PASS（文面修正反映） | Type A/A-ext/sx_/DCHK-ALT2/caproute/bp2/E経路とも不等式・恒等式に依拠し、ゲートは回帰確認。z_確定基準とゲート限界、val会計の補題明示形をリーフに追記 |
| 4 非直線δ会計 | 要修正→反映、著者確認1点 | λ_p≥δ_p は R2 §2.5(i) 依拠を明記。列挙完全性の論証を追記。add-back長さ＝λ_p の同一性は著者確認待ち。y·DL前提を追記 |
| 5 パラメータ変更・生成器 | PASS | 上限短縮で判定は落ちていない（上限到達は代替確定か不使用として会計）。Z1適応は範囲限定が記録上明確 |
| 6 c0異常 | PASS | 再実行再現＋消失位数計算が結論を支える。調査スクリプト所在（自宅PC /tmp/c0inv/、未保存）をリーフに明記 |
| 7 cgs構築 | PASS | 逐語接合で同量。d16同型接合55/55再現の引用を追記 |
| 8 scan生成器・Type B | PASS（文面修正反映） | §8.3/§5.5 の byte一致記述を記録どおりに是正（f_/c_ byte一致、x_はFIXC/FIXE一致）。generic種数7の論理を一文追記 |
| 9 B7棚卸し算術 | PASS（文面修正反映） | base points 80族・extbound 115族の内訳（no-rep2 2族）を明記。件数・結論不変 |
| 10 実装事故 | PASS | 機械照合済み（++波及限定、audit (f) 210/210 等） |
| 11 上限到達を閉鎖に数えない | PASS | 機械照合済み |

## 項目2の詳細（判定不能の根拠）

- 被覆: h1_cont.json は44,350件全キー、非空18,159・空26,191。odd-contact後
  19,799件中 jobs 11,578件全件 .out あり。containment分8,221件は差し引きで、
  直接数えた記録はない（会計は整合）。
- fast-genus bound の方向は R2 T3＋Lemma G で正しい（mod p メンバー integral
  が前提。リーフ §3 に前提を明記した）。
- containment の含意（「既知曲線を含む ⇒ 全メンバー可約」）の定義・根拠が
  リーフにもラボ一次記録にも無い。d16 では containment は prefilter にすぎず、
  contained 964件は Lemma G 剰余界（lg tally 494＋470、rr 14）で閉じた。
  R2 は containment mod p を wrong direction（M1′）として置き換えた経緯を
  記録している。32R-85原本に別の論証（標数0での固定成分確認、剰余界等）が
  ある可能性は否定できないが、自宅PC不使用の本監査では確認できない。
- リーフ §3 にはこの条件付きである旨を明記した。解消条件: 32R-85原本の
  該当箇所を確認し、橋があればリーフに引用する。無ければ8,221件への
  lg相当の追加処分（PC計算）か、主張の弱化が要る。
- **原本確認（2026-12-13夜、ユーザー許可、読み取りのみ）**: 橋は無い。
  - `fasth0v2.contained_curves` の定義は「唯一の mod p メンバー F が
    V(Γ, c_Γ+1) に入る既知曲線 Γ（1..92）の列挙」であり、標数0への
    論証は含まない。`prep_h1.py` は contained を genus jobs から外すだけ。
  - 32R-82: 「Containment prefilter: 18,159 members contain a known curve,
    so they are reducible.」32R-85: 「Together with the containment-closed
    reps (h1_cont.json) this closes h0 = 1 at d = 18」。32R-83 に
    containment の論証なし。いずれも M1′（`AUDIT-PACKAGE-32-02-D12-D16-R2.md`
    T2 行: known-curve containment mod p は wrong direction、置換は
    Lemma G on the reduction (T4′) または exact h⁰ over Q(ζ8) (T2′)）の
    推論をそのまま使っている。
  - d18 向けの代替処分（lg／pic0／cgq／cgp 相当のツリー・記録）は原本
    `stoll/`（cgq・cgp・pic0 は d14/d16 用）にも `/root/d18-h2h3` にも
    ラボ記録にも無い。`h1_cont.json` 実測: 44,350キー、非空18,159・空26,191
    （会計は整合、None 0）。
  - 追加処分の範囲（d16 型、8,221件）: 既知曲線を除いた剰余への Lemma G
    剰余界（lg 相当、全件）＋剰余が既知曲線のみの分は exact h⁰ over Q(ζ8)
    （pic0 相当）または Lemma K の h⁰ 論証＋剰余が低種数の分は cgq/cgp 型の
    個別処分。d16 の内訳は containment 1,365件中 Lemma G 773・exact 391・
    剰余個別 201。d18 の内訳は剰余を計算するまで不明。規模は fast-genus
    jobs（平均14秒、32R-82）と同級と仮定すれば 8,221件×十数秒〜1分、
    10並列で数時間級（大まかな見込み、未測定）。確認法（Type A 等）で
    短縮できるかは設計次第。実行はユーザー判断（本番投入承認）。

## 文面修正の反映一覧（結論・件数は不変）

1. §0・§1・§7・§8 item1・App. A.3: 32R-86項目2の E03 (1)＋E04 依拠明記。
2. §5.6 base points: 80族＝75判定＋異常3＋no-rep2 2族 bp2判定。
3. §5.6 extbound: OK92＋CHECK21（113族）＋no-rep2 2族OK＝下流115族。
4. §5.5: z_確定基準（2026-12-10ユーザー決定、ゲート未発火経路、再オープン
   条件）、val会計の補題明示形、generic種数7の論理、s_ゲートの限界。
5. §5.6 δ会計前提: R2 §2.5(i) 依拠、列挙完全性の論証、y·DL前提、
   add-back同一性の著者確認フラグ。caproute LB10 の保守側接続。
6. §8.3: x_ byte一致記述の是正、cgs d16 55/55引用。
7. §1 μ層の出典、§3 integral前提と containment 条件付き明記、§4.5 c0
   調査スクリプト所在。

## 残る判断

1. 項目2: 原本確認済みで橋なし。8,221件への d16 型追加処分（PC計算、
   本番投入承認）をやるか、主張を弱化するかのユーザー判断。
2. 項目4: add-back長さ＝λ_p の著者確認。
3. パッケージ配置（リポジトリ書き込み・PR）の承認。code/results/logs収集は
   自宅PC原本参照が要る（`AUDIT-INDEX-D18.md`）。

## 追記（2026-12-14、Lemma K適応と項目4の確認）

- **Lemma K d18適応：確定。** d16-all-classes PAPER §2 Lemma K の証明は最終段以外
  次数に依存しない。LG-ONLY-KNOWN は Bp（D曲線を飽和除去した残余）から92既知曲線を
  全て飽和除去した剰余が dim<2 であることであり、D部分は既知曲線（label≤92）か
  例外曲線 E_p（label>92）なので、M_p の支持は92既知曲線＋48 E_p に含まれ、Lemma K の
  仮定と一致する。次数会計：18 = Σ a_i(K·Γ_i)、K·Γ_i∈{0,2,4}（0はE_pのみ、次数寄与なし）
  より Σa_i≥5、D₀ が整なら単項 a_i=1 で次数≤4≠18 となり不可能。例外条項
  （単一既知曲線のクラス）も d=18 では起きない。論証を LEAF-D18.md §3 に書き込んだ。
  8,221件の閉鎖自体は lg/rr ジョブ結果待ちであり、適応の確定とは区別する。
- **項目4 add-back長さ＝λ_p：記録で確認できる範囲は確認済み、残りは前提のまま。**
  確認できたこと：add-back スキームは新規の量ではなく、同一の critical scheme Zraw に
  方程式（l_i=0、node超平面 h=0、LC=0）を追加し他の locus を飽和で除いた閉部分スキーム
  ／局所化である（`h2h3-exec/b7prod-f/build_addback.py`、`build_gamma.py` の
  「Partition of critical scheme Zraw」）。ab2c も g3（nodeで消える generic 形式）による
  飽和で node を除いた Zraw の部分スキームである（B7-CAPROUTE-DESIGN.md §10.6）。
  したがって add-back の長さは同じ crit scheme の点における局所長さの商・局所化であり、
  重なりによる二重数えは bound を大きくする側（安全側）にしか働かない。
  確認できなかったこと：Zraw の fibre 長さが Σ_p λ_p（λ_p＝Milnor数、R2 §2.5(i)）に
  等しい／それを上から押さえるという extbound 装置自体の同一視は、記録上「既存前提」の
  ままで、独立の証明はラボ記録に無い。ab2 入力ファイル自体も自宅PC側にあり未照合。
  よって項目4は「add-back が別量でないこと」は確定、「fibre長さ＝Σλ_p」は前提として残る。

## 追記（2026-12-14、項目2の追加処分結果）

- 井澤PCで lg段8,221件完走（照合サンプル3件一致後、2並列・cap600）。
  tally.json と `.out` 全件再計算が完全一致：判定確定8,221／上限到達0／
  エラー0。内訳は integral 4,554（剰余bound 2–9、全て≥2、Lemma G閉鎖）、
  only-known 3,651（Lemma K閉鎖）、not-a-curve 2（key 672481・921056。
  Bp自体が単位イデアルで支持がD曲線内に含まれる only-known の強い形、
  Lemma K閉鎖）、reducible 14。
- rr段（cap1800）：13件 GENUS-SUM 6 で閉鎖、**1件（key 29818）上限到達**。
  他13件は各4秒以内で、詰まりは minAssGTZ と見られる。閉鎖に数えていない。
- 項目2の状態：**8,220/8,221 解消、残り1件（key 29818）の個別処分待ち**。
  処分案は平面像因子での飽和分割ジョブ等（`h1-containment/STATE.md`）。
  Singular が要るためクラウドでは実施不可。
- 項目4（fibre長さ＝Σλ_p）は著者確認待ちのまま切り分ける。
- リーフ §3・§7・冒頭status行を現状に合わせて更新した。

## 追記（2026-12-14、key 29818 個別処分・項目2解消）

- key 29818 を自宅PCで個別処分（ユーザー承認 2026-12-14 16:48 JST、
  nice 10・1並列・cap1800、実測7.6秒）。方法は平面像因子の genus 測定：
  平面像（degree 16、剰余 degree との一致は lg tail で照合済み）が
  次数8の因子2つ（重複度1）に分かれるため、各因子へ双有理に写る成分が
  ちょうど1つずつあり、成分種数＝平面因子種数 3＋3、GENUS-SUM 6 ≥ 2 で閉鎖。
  ゲートとして rr 閉鎖済み3件（669945・670673・949486）で同法が
  GENUS-SUM 6・成分次数8＋8・genus 3＋3 と一致することを確認してから適用。
  ジョブ・出力は `h1-containment/results/split_*.sing` / `.out`。
- 項目2の状態：**解消（8,221/8,221 全件閉鎖、OPEN 0）**。
  リーフ §3・§7・冒頭status行の条件付き表記を外し確定形にした。
- 項目4（fibre長さ＝Σλ_p）は著者確認待ちのまま切り分ける。
  読み監査は項目4を除き PASS と言える状態。
