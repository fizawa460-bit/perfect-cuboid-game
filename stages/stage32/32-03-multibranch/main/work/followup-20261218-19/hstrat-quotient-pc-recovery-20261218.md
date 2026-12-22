# 商多項式ファイルの自宅PC回収の試行（2026-12-18 20:29 JST〜）

## 結論（先に）

- 回収はできていない。自宅PCへのSSH接続が、この実行環境の
  外向き制限で拒否された（CONNECT 403 Forbidden、
  backgroundEgressRestrictions: read_only_preparation）。
  PC側の問題かどうかの判定はできていない。Tailscale自体は
  Connected で、PC（DESKTOP-39B3MEH）は一覧に居る。
- したがって商多項式の係数は新たに得られておらず、e_Q の判定は
  前回記録（hstrat-quotient-poly-20261218.md）のまま変わらない。
  - Q16（p=5、0211型16点）: e_Q = 10 で確定（1件）
  - Q21（p=5、1111型21点）: e_Q ∈ {6, 12}（2択のまま）
  - Q28（p=7、112233型28点）: e_Q ∈ {8, 16}（2択のまま）
  - 商多項式の係数: 3件とも未生成
- 物差し（閉じた行1/6、H_strat道具なし）は動いていない。

## やったこと

- 一次記録2件（商多項式の記録、自宅PC回収の記録）を読んだ。
- TOOLS.md / AGENTS.md の手順どおり SSH を1回試みた
  （-i /home/hatch/.ssh/id_ed25519、ProxyCommand、
  -o UserKnownHostsFile=/home/hatch/.ssh/known_hosts 必須）。
  結果は上記の403で、接続自体が成立していない。
  拒否された経路を別経路で迂回はしていない。
- ローカル（~/workspace、深さ6まで）に候補ファイル
  （*1111*.pkl、*0211*.pkl、*112233*.gp、full1111*、poly1111*）は
  無いことを確認した。あるのは生成スクリプト側だけ。
- 生成スクリプト（q10配下、テキスト読みのみ・実行なし）から、
  探すべきファイル名を広げた。次回探索では下記も対象に入れること:
  - 1111系: full1111.pkl、poly1111_q2.pkl、fib84.pkl、w42.pkl、
    n0inv_84_*.pkl、pats1111_*.pkl
  - 0211系: full0211.pkl、full0211_1300.pkl、layer0211.pkl、
    iota0211.pkl、inv0211.pkl、iotaq0211.pkl、layerpoly_a0.pkl
  - 112233系: poly7_112233_f28.gp、その他 *112233*.gp
  - スクリプト内の作業場所は /home/user/q10/ と書かれている。
    自宅PC側では claudework 配下だけでなく、WSL /root 配下と
    q10 という名前のフォルダも探す価値がある。

## 残る穴と次の判断点

1. 回収そのものは、SSHが通る実行環境（メインチャット側）で
   やり直す必要がある。手順は従来どおり読み取りのみ、
   小さいファイル（合計数十MB以内）を
   hidden_files/quotient-pc-recovery-20261218/ へコピーし、
   pickle は pickle.load せず pickletools 等で構造確認を先に行う。
2. 係数が得られたら、Newton hull・良い点/分岐点の数
   （Q16 良い6・分岐10、Q21 良い9・分岐12、Q28 良い12・分岐16）と
   照合したうえで、残余多項式（F_p上）の因子分解から
   Q21 {6,12}・Q28 {8,16} の2択が決まるか判定する。
3. GitHubへのpush/PRは今回もしていない。PC上の元ファイルは
   触れていない（接続できていないため）。
