# 次数10 の種数2の脚の数え直しと判定（2026-12-30）

元の道具は `../genus2/`（#1996、別スレッド）と `MB104/route-E/slack0/wk/speedup-20261118`・`numeric-upto5-20261118`。ここの script は /tmp/g2 にそれらを置いて動かした（パスは書き換えて使う）。

- `fpx.py GLOB out.pkl`: 脚ごとの指紋（L₀ の6点の4点部分集合の j 15個＋α の二重点 d と3点の j 20個、メビウス不変）と、`../genus2/periods.py` の complement_test（補空間 E″ が E と同種か）。
- `dedupe.py`, `upd.py`: 指紋を相対 1e-6 で比べて重複を除く。同じ指紋の脚は同じ (U, ω₁) を与えるので、E″ の判定はどちらでも同じ。
- `mkseeds.py`: 重複を除いた脚を `mono6.py` の種にする。
- `bo10.c`: `speedup-20261118/braid_orbits.c` の MAXN を 10 にし、群の位数の計算（n ≤ 8 専用）を外したもの。置換の組の組みひも軌道を数える。
- `deg10_distinct_legs.csv`: 重複を除いた 628 本の脚ごとの判定（`E2_isogenous_to_E` が 1 の脚は無い）。
- `hp_*.wl`, `hp_results.md`: 倍精度で判定できなかった3本の高精度の判定。
