# stage32-03 真ん中: Claude スレッドの作業記録（2026-12-11〜12-17 のスナップショット）

この フォルダは、Claude の会話（スレッド）の中で進めた stage32-03 の研究の記録を、会話が閉じても追えるように残したものです。
元はプロジェクトの共有フォルダ（`.task-notes/`）にだけあり、リポジトリには入っていませんでした。
2026-12-17 時点の写しです。研究スレッドはこの後も動いているので、これより新しい結果はここにはありません。

**読み方の注意（大事）**
- ここにあるのは作業メモです。「証明」と書いてあっても、多くは Claude だけが書いた未監査の筋です。各項目の「種類」と「監査」を見てください。
- 監査はすべて Claude（別スレッドやサブエージェント）による独立監査です。人間の査読はありません。
- リポジトリの研究クレジットの規則（AGENTS.md の Research credit and claim promotion）に沿って、このフォルダは何のクレジットも主張しません。完全直方体の有無についても何も主張しません。
- 下の表は、共有フォルダの一次資料（LEDGER.md、AUDIT-*.md、audit-*.md、各スレッドの working-notes.md）に書かれていることだけをまとめました。書かれていないことは足していません。

## 目標（2026-11-19 のユーザーの決定）

k=8・γ=0・余り(0,0)・混合型で Problem W に解がないことを、**全次数で**閉じる。完全直方体の有無そのものは目標ではありません。

## いまの状況（12-17 時点）

- **全次数で閉じた行: 6行中1行**（この期間で増えていません）。
- 対の帳簿（p=17〜41、2094対）で見ると、弱い形（H_strat）だけで閉じうるのは偶型＋{a,a,r,r}＋虚数乗法の 225 対（11%）。残り 89% は強い形が前提です（`UAJr…/LEDGER.md`）。
- 「強い仮定（全層同時）」は偽と分かり、3つ組・奇型の側は p ごとの証明書しか残っていません（`MNJd…/TRIO-BRAID.md`、ℓ=2 スレッド §90）。

## 主な結果

フォルダ名は長いので、表では先頭の数文字（例 `R3tQ…`）で書きます。対応は下の「スレッドの一覧」にあります。すべて `threads/` の下です。

| 結果 | 種類 | 監査 | 新規/既出 | 場所 |
|---|---|---|---|---|
| 上限 10^42.11（E19 §22 の定数の鎖）を手元で再現 | 計算 | — | 既出 | `R3tQ…/working-notes.md` |
| 上限 **無条件 10^21.52**（2027-01-02 注: 古い値。12-18 に監査済みで **10^8.6671** に更新、`../claude-threads-20261218/README.md`・`audit-K1.md`。「無条件」は全成分 φ_g = id を仮定しない意味）、床 **10^8.27**（E19 §7–17 の筋の枠内）。部品は P″・種なし 19→11・係数 1/2・定理 C″ | 証明（筋）＋計算 | 監査済の組み合わせ（P″ 条件つきPASS、種なし19・11 PASS、係数1/2 条件つきPASS、C″ 条件つきPASS） | 新規 | `R3tQ…/working-notes.md`、`audit-Pdd.md`・`audit-seedless.md`・`audit-seedless2.md`・`audit-coef2.md`・`audit-Cpp.md` |
| 上限 10^19.91（殻の減衰） | 証明（筋） | 条件つきPASS（audit-coef3.md。上限スレッドのメモでは未監査扱いのまま、と説明書スレッドが注記） | 新規 | `R3tQ…/sub-coef3.md`、`audit-coef3.md` |
| 上限 **10^16.81**（殻の数え方を変えた） | 証明（筋） | 条件つきPASS（書き足し3点） | 新規 | `R3tQ…/sub-shellK.md`、`audit-shellK.md` |
| 上限 10^14.88（定数の詰め、全5段） | 証明（筋） | 条件つきPASS。監査の指摘（3巡回型の成分の数え漏れ）は筋で塞いだが、その部分は未監査 | 新規 | `R3tQ…/sub-tight.md`、`audit-tight.md`、working-notes 6巡目 |
| 上限 15.18（−12 を使う）・島の個数 M_r の補題 | 筋 | 未監査。M_r の上界は示せていない | 新規 | `R3tQ…/sub-shell12.md`、`sub-Mr.md` |
| (C2) の対の帳簿 p=17〜41: 計 2094 対（3つ組 1725、奇型 144、偶型 176、{a,a,r,r} 42、虚数乗法 7）と、補題ごとの効き | 計算（組合せで厳密） | 未監査（p=11・13 の既知値と一致） | 新規 | `UAJr…/LEDGER.md`、`ledger.py` |
| p=11 の (C2) は 16 対すべてで別物の証明書 | 証明・計算機（一部は自宅PC の census に依る） | 未監査 | 新規 | `2Mtha…/SMALL-ELL-SHAPES.md` §66–67 |
| X158 は FAIL（層の大きさは数字の組だけで決まる）。数え直しと {0,0,m,m} 対の全次数の筋 | 監査で否定、数え直しは筋 | X158 FAIL（AUDIT-2-RESULT.md。このファイル自体は共有フォルダに無く未収録） | — | `2Mtha…/SMALL-ELL-SHAPES.md` §65 |
| S44 a=1 系列: 層の大きさの全 p 下界 N > (m+1)·C(p+1,3) | 証明（初等） | PASS（AUDIT-ALT-D の節3） | 新規 | `MNJd…/s44/S44A.md` |
| S44 a=1 を全素数で | 証明（筋） | p≡3 mod 4 条件つきPASS、p≡1 mod 4 は直し（§117–§119）の後で条件つきPASS。行を閉じるには H_strat が前提 | 新規 | `4RSx…/AUDIT-ALT-D.md`、`2Mtha…/SMALL-ELL-SHAPES.md` §115–§119、`LEDGER.md` |
| 交互側 alt(d)=d·s(d)/6（全次数） | 証明（Engel の定理の当てはめ＋計算） | 条件つきPASS | 式の形は新規、道具は既出 | `4RSx…/AUDIT-ALT-D.md`、ℓ=2 §113–§114 |
| 隣り合わせ側 s_adj = m·C(p+1,3) | 証明 | PASS | 新規 | 同上 §104.2 |
| s_neg の式（計算機援用） | 証明（計算機） | 未監査 | 新規 | ℓ=2 working-notes 176、§119 |
| a=2 の式: 隣り合わせ側（§116）・交互側（§120） | 数値（26点・28点で当てはめ、余りあり） | 未監査 | 新規 | `2Mtha…/working-notes.md` 174・177、`code-a2/` |
| a=2 の y↦−y 固定数 96·n_V(2,m−2) の式（全 n≡1 mod 4） | 証明（Engel の重さ上界の読みが未監査） | 未監査 | 新規 | `CkR2…/working-notes.md` T9–T12 |
| y↦−y 固定類: 商被覆との1対1、偶奇、存在（全 p≡1 mod 4、SWZ に依らない） | 証明 | 未監査 | 新規（個数式は既出） | `CkR2…/working-notes.md` T1–T4 |
| 補題8(2)「素数 p・a≠r なら n_V 偶数」は偽 | 数値 | 未監査 | 新規 | 同 T11 |
| S41・S43 | 証明（S43 は自前の構成で p≤151 全 15536 型を確認） | S41 PASS、S43 PASS | — | `Sbox…/AUDIT-S41-S43.md` |
| S45: s<N を全 p で（SWZ 依存を除去）、S46（p≡1 mod 4 の {a,a,r,r}） | 証明（筋）＋p≤151 の計算機確認 | 未監査 | 新規 | ℓ=2 working-notes 150–156 |
| 中心化群: 隣り合わせの奇型で「C が奇数位数」は p=7・11・13 で成立。3つ組の層は p=11・13 すべて、p=17 は12組中8組で自明。全 p は届かず | 計算機（有限計算として厳密） | 未監査 | 新規 | `X3KZ…/working-notes.md`、`cz/` |
| 奇型に奇数固定の元: p≤13 の奇型5型すべてで存在 | 数値（計算は厳密） | 未監査 | 新規 | `6E2S…/working-notes.md` |
| 強い仮定（全層同時）は Q 有理な対称 y↦−y と矛盾 → 組み紐の道は閉じた | 証明＋反例（p=7・11） | 未監査 | 新規 | `MNJd…/TRIO-BRAID.md` |
| 定理 R₂（(a,a) 列・素数 p≥7 で両脚良還元） | 証明の草稿 | 条件つきPASS（直し3点） | 新規 | `1eB76…/R2-DRAFT.md`、`AUDIT-R2.md` |
| 壁①′（素数次数）の現状まとめ（Z19・Z29・Z31 など） | 筋＋数値 | 未監査。Z55〜Z58 などは別途監査（PASS／条件つきPASS） | 新規（SWZ 定理8.5 は既出） | `19eq…/WALL1-SUMMARY.md`、`AUDIT-Z55-Z58-RESULT.md` |
| X137〜X144・X149・X150 の監査 | 監査 | 条件つきPASS（X150 は PASS） | — | `2Mtha…/AUDIT-X137-X144-RESULT.md` |
| PR #1947（d18-unibranch）の監査 | 監査 | 条件つきPASS（FAIL なし、1項目は未確定） | — | `6FZ7…/AUDIT-PR1947.md` |
| 自宅PC での計算（X147・X148・ジョルダン）の計画と結果の読み方 | 計画 | — | — | `2Mtha…/PC-HANDOFF.md`、`PC-PLAN-X147-X148.md`、`OUTCOME-TABLE.md`、`pc-x147-x148/` |
| 案の索引（X01〜X121 の1行要約、12-11 の案100行、番号の衝突） | 索引 | — | — | `D3S1…/INDEX.md` |

## スレッドの一覧（`threads/` の下）

| フォルダ | 中身 |
|---|---|
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8` | **ℓ=2 スレッド（主）**。軌道ごとの打ち消し、補題K、H_strat の分割、(C2)、S41〜S46、a=1・a=2 の式。`SMALL-ELL-SHAPES.md`・`HSTRAT-SPLIT.md`・`report-l2.md`・`working-notes.md` が本体。計算コード多数 |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4` | 上限削り（10^42.11 → 10^14.88）。`sub-*.md` が部品、`audit-*.md` が監査 |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmkUAJrYj3GR2mjnMeu5fNoTw` | (C2) の対の帳簿 p=17〜41（`LEDGER.md`） |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmkMNJdaw6r4CjNTWZu4Lpgjm` | 3つ組の仮定を外す（`TRIO-BRAID.md`）、S44 a=1（`s44/S44A.md`） |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmk4RSx6Uaa4r1U4AcNKzpgYY` | 交互側の式と S44 a=1 の独立監査（`AUDIT-ALT-D.md`） |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmkCkR2HBhcyAxjqoQtKGqjNb` | y↦−y 固定類の偶奇（小補題8）、a=2・a=4 の n_V |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmkX3KZz1U1uYq5ZC9q57RuAj` | 補題5: 隣り合わせ層の中心化群が自明か（`cz/`） |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmk6E2SF7ebNBMLDG8WDG5gLr` | 補題4: 奇型の対に奇数固定の元 |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmkSboxYcKqpdbVShL3GgyhUR` | S41・S43 の監査（`AUDIT-S41-S43.md`、`work/construct.py`） |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmk19eqgZm7neK3eKEvuXha5r` | 壁①′（素数次数、W）。`WALL1-SUMMARY.md`、`AUDIT-Z55-Z58-RESULT.md`、`INDEX-ADD-wall1.md` |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmk1eB76CnaL3xZtwQySAA1e7` | 真ん中・主の型。定理 R₂ の草稿と監査 |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmk142LPuAySjd28YcB8b86Pc` | 定理 R₂ の独立監査のメモ（結果は上のフォルダの `AUDIT-R2.md`） |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmkQNbB4t2Xx25QpDDfTryGo5` | X137〜X144・X149・X150、Z55〜Z62 の監査メモとスクリプト |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmkD3S1QgVS49LvFZUvQkFQae` | 案の索引（`INDEX.md`） |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmkDQKALUzSY6bAJpofYQYfFe` | ℓ≤p/2 での安定還元の深さ（n₀ の付値の分布） |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmkF7npzgUMv9Bvrdexq6AN4L` | 次数8・9の脚の 7 での還元と B01 の線 |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmkSgqxmPEX1XfmE71oLB9R8c` | Y01 の小さい素数の寄与（前提が崩れて打ち切り） |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmk6FZ7aspFEZ8EtNS2bZLN8t` | PR #1947 の監査 |
| `cmsg_01Bdkah1Y5CGYoh5mZpgJCmkUSNs3aMbT5mr4sP7g4M8BJ` | 説明書ページ作成のメモ（ページ本体は claude.ai 上で、ここには無い） |

メモの中の `../cmsg_…/ファイル名` という参照は、`threads/` の下でそのまま通ります。

## 入れていないもの

- **自宅PC の計算結果（RESULTS.md など）**: PC 側にあり、Claude の側から読めないので未収録です。
- **大きな生データ** `*.pkl`（65 ファイル、約 19MB。中心化群の計算の中間データなど）: 再計算できる中間物なので除きました。
- Python のキャッシュ（`*.pyc`）、ビルド済みの実行ファイル3つ（C から作れる）、空のファイル。
- メモが `/home/user/...` を指しているファイルの多く（会話の作業ディレクトリにあったもので、もう残っていません）。
- `AUDIT-2-RESULT.md`（X158 FAIL の監査）は共有フォルダに見当たらず、未収録です。
- 研究と関係のない1スレッド（GitHub の通知メールの確認メモ）。

## 再現について

コードは Python 標準ライブラリ（一部 numpy）と C で書かれています。作業環境では PARI/GP・sympy・msolve が使えず、一部は Wolfram の評価器で計算しました。自宅PC 向けの手順は `2Mtha…/PC-HANDOFF.md` にあります。
