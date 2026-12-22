# Stage32 32-03 multibranch（credit 0）

## 普段見るのは `main/` だけ

stage32-03「真ん中」の作業場所は [`main/`](main/README.md) です（2026-12-22 に `MB104/route-E/stage32-03-middle/` から移しました）。

- **最新状態の正本**: [`main/claims/CLAIM-STATUS.md`](main/claims/CLAIM-STATUS.md)
  確定・条件付き・穴あり・未監査・死亡の区別はここが最新。
  「文献にない」は死んだ意味ではない。既存定理では届かず、自前証明は未着手、という意味。
- **入口**: [`main/README.md`](main/README.md)
- **土台文書の索引**: [`main/foundations/FOUNDATIONS.md`](main/foundations/FOUNDATIONS.md)
- **帰着と接続**: [`main/reductions/REDUCTIONS-AND-LINKS.md`](main/reductions/REDUCTIONS-AND-LINKS.md)
- **作業記録**: [`main/work/`](main/work/)
- **監査記録**: [`main/audits/`](main/audits/)

## 新しい記録の置き方

- 新しい記録は `main/` の下に、カテゴリのフォルダ1段で置く（`claims/`、`reductions/`、`foundations/`、`audits/`、`work/`、`home-pc/`、`sources/`）。
- 日付だけのフォルダや、深い場所（`MB104/route-E/...` の下）には増やさない。
- 成功したときに「どれがどこにあるか」は、この案内と CLAIM-STATUS から辿れる形を保つ。

## 古い記録・移行メモ

普段は読まなくてよい部分です。過去の経緯を調べるときだけ使います。

### 古い入口と台帳

- 古い台帳（最新ではない）: [`MB104/route-E/archive/`](MB104/route-E/archive/) の `IMPOSSIBLE.md`（2026-12-10 で更新停止）、`IMPOSSIBLE-SUBNUMBERS.md`、`IMPOSSIBLE-TYPES.md`。
- route E の目標とフォルダの地図（2026-11-19）: [`MB104/route-E/GOAL.md`](MB104/route-E/GOAL.md)（記録のみ、credit 0）。
- MB104 の起動メモ（2026-11-02）: [`MB104/CLAUDE-START-HERE.md`](MB104/CLAUDE-START-HERE.md)（案内のみ、正本ではない）。
- route-E 直下の土台文書（E01〜E52、AUDIT-CLAUDE-*）と日付ごとの写し `claude-threads-20261217/`・`claude-threads-20261218/` は `MB104/route-E/` に残しています。`main/` の文書から参照しています。

### フォルダの中身

- `STATE.json`、`MISSION.json`、`PREFLIGHT.json`、`LIVE.json`、`fib/`: 過去の制御記録で凍結済み。場所の参照だけ更新し、凍結した監査・credit の状態は変えていない。
- `MAIN-START-HERE.md`: `stage32mainbatch` が選ぶ内部の実行契約。普段の入口ではない。
- `MB101/`: 正規化プロファイルの保持結果と元の Python 検証器。
- `MB102/`: 枝・delta・種数の保持結果と元の Python 検証器。
- `MB103/`: Aut(S) 軌道商の意味づけと元の Python 検証器。
- `MB104/`: 保持した検証・数値ファイル107件、Genus7 の過去の資料と runkey。元の Python ソースは保存（Genus7 の3ファイルは `d13afbb1a693a5547bebd31ec6fbcc04a7648f05` からバイト一致で復元）。
- `MB104/drive-research/`: Google Drive の研究・監査・証拠ファイル170件（SHA256SUMS つき）。Drive は 2026-11-02 に凍結し、この写しが最終の読み取り専用版。正本は GitHub だけ。

### 2026-11-02 の移行（PR #1846）の注意

- このフォルダ `stages/stage32/32-03-multibranch/` が唯一の正規の場所です。前の `stages/stage32/final-chain/32-03-multibranch/` は削除し、シンボリックリンク・別名・複製は置いていません。前の `stages/stage32/mb101/`・`mb102/`・`mb103/` の浅い写しも削除済み。過去のコミットと PR には出所が残っています。
- ここの Python ソースは移行前の Git blob そのままで、新しい場所で動くように直したものではありません。MB101〜MB104 の Python ソースと過去のソースロックは変えていません。Stage32 の現行の案内ポインタと STATE のパス情報はこのフォルダを指しますが、Python のリポジトリ根の深さ、ソースロックされた過去の実行の前提、GitHub Actions は実行時の移行が済んでいません。この場所から呼んだり、ワークフローが走ったりすると失敗することがあります。
- ユーザーの指示で、ワークフローの配線・CI の修正・検証器の再実行は含めていません（`stage32-main-startup-authority.yml` は 2026-11-02 にリポジトリ設定で無効化、`stage32-claim-frontier-integrity.yml` は有効のまま）。古いワークフローを、検証済みの移行であるかのように走らせないこと。実行が本当に必要になったら、必要な入口とそのロックだけを直し、exact head で試してから使う。

この案内は場所の整理だけです。数学の証拠を認めたり外したりせず、凍結した監査を解かず、受け手・有効性・定理・端点の主張を昇格させず、マージも許可しません。
