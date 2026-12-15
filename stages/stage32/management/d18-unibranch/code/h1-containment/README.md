# izawa-h1c-package — 次数18 h⁰=1 containment 8,221件の追加処分（lg段）

井澤PC（WSL、ユーザー izawa）で回すためのパッケージ。Singular 並列は2本まで、
nice 10。途中で止めても、同じコマンドを再実行すれば終わった分はスキップされる。

## 前提

- Singular 4.4.1（`Singular --version` で確認。無ければ `sudo apt install singular-ui`）
- python3（標準ライブラリのみ）
- `targets.tsv`（対象8,221件のリスト）が同梱されていること。
  無い場合はまだ本番に入らないこと（データ段取りは DESIGN.md 参照）。

## 手順

```
tar -xzf izawa-h1c-package.tar.gz
cd izawa-h1c-package
sha256sum -c MANIFEST.sha256

# 1. 照合サンプル（d16の既知ジョブ3件：integral / only-known / reducible）
printf 'lg_0\nlg_666\nlg_1008\n' > verify/verify_jobs.txt
python3 run_jobs.py verify verify_jobs.txt 600 2
for j in lg_0 lg_666 lg_1008; do diff <(head -n -1 verify/$j.out) <(head -n -1 verify/expected_$j.out) && echo "$j OK"; done
```
3件とも差分なし（最後の `time N` 行を除く）を確認してから本番へ。
差分が出る・数分以上かかる場合は本番を始めず、結果を貼って知らせること。

```
# 2. ジョブ生成（数分程度）
python3 gen_lg.py targets.tsv        # jobs/lg_*.sing 8,221件 + jobs/lg_jobs.txt

# 3. 本番（2並列、上限600秒/件）
nohup python3 run_jobs.py jobs lg_jobs.txt 600 2 > run_lg.log 2>&1 &

# 進捗確認
pgrep -c Singular ; ls jobs/*.out | wc -l ; tail run_lg.log
python3 tally.py jobs                # 四分カウント表示（実行中でも可）

# 4. 終わったら集計と持ち帰り
python3 tally.py jobs
tar -czf izawa-h1c-results.tar.gz jobs/*.out run_lg.log tally.json reducible.txt low.txt cap.txt
```

## 止め方・再開

- 止める：`pkill -f run_jobs.py ; pkill Singular`（終わった分の `.out` は残る。
  実行中だった分は `.tmp` のまま残るが、再開時に上書きされる）
- 再開：手順3のコマンドをもう一度打つだけ。`.out` がある分はスキップされる。

## 結果の読み方（tally.py の四分カウント）

- verdict determined のうち closed（integral + only-known）が閉鎖確定分
- stage2 needed（reducible / low）は第2段（rr等）へ回す分。判定は確定している
- cap-no-verdict は上限600秒到達で判定なし。上限を上げて再実行する候補
  （`cap.txt` の分だけ `.out` を消して再実行）
- unstarted は未着手

第2段（reducible分）まで回す場合：
```
python3 mkrr.py
python3 run_jobs.py jobs rr_jobs.txt 1800 2
grep -h "GENUS-SUM" jobs/rr_*.out | sort | uniq -c
```
GENUS-SUM ≥ 2 が閉鎖。持ち帰り tarball に `jobs/rr_*.out` も含めること。
