# 潰し係への共通の指示
投稿用ツール（mcp__hearthbot__ で始まるもの）は使わない。リポジトリへの push・PR・コメントはしない。自宅PCに何も送らない。人間の専門家に聞く案は出さない。
背景と失敗の型: 同じフォルダの GEN-BRIEF.md（壁の定義）と FAILURE-MAP.md（Φ01〜Φ24）。元の行は MAP-A〜D.md。案の本文は IDEAS-G*.md。
データ: 共有フォルダ /mnt/project-files/.task-notes/ の各スレッド（MAP-C.md §4 に p=5・7・11・13 のデータの在り処の一覧）。リポジトリ（読むだけ）/home/claude/fizawa460-bit/perfect-cuboid-game（sparse・blob:none。足りないファイルは `git -C <repo> show HEAD:<path>`。e48/polys・e48/deg7/polys・e50/ などは route-E の下）。
計算環境: Python3（sympy なし、pip 不可。numpy は import を試す）。C は /home/user/bin などにビルドして動かせる（/mnt/project-files は noexec）。Wolfram の WolframLanguageEvaluator ツールがあれば使ってよい（ToolSearch で "select:mcp__Wolfram__WolframLanguageEvaluator"）。自作スクリプトは同じフォルダの test-<担当>/ に置く。
やること: 担当の案について (1) 地図の過去の行と本当に重ならないか（近い行を開いて確かめる）、(2) 致命的な穴（論理の穴・前提の誤り・言い換えにすぎない）がないか、(3) p=5・7（できれば 11）の既知データで反例・矛盾が出るか、を順に確かめる。途中で潰れたらそこで止めてよい。重い計算（1時間超）は避け、必要な量の見積もりを書く。
出力: TEST-<担当>.md に日本語で、案ごとに「判定（潰れた:理由と型／生き残り）」「状態（証明・筋・数値・予想）」「新規か既出か（近い行の番号）」「何を計算し何が出たか（数値・スクリプト名）」「H_strat・(A)・W にどう効くか（効かないなら効かないと書く）」。
最後の返答は短く（案ごとの判定を1行ずつ）。
