# 監査側の再計算（2026-12-10）。G=../e51、各行の後に: msolve -t 4 -f NAME -o NAME.out; python3 sqf.py NAME.out
# 結果は rerun.log（ファイル名 p 商の次元 [消去多項式の次数, gcd(f,f') の次数]）
python3 $G/genr.py 5 65521 x 1 2,2,1 2,1,1,1 "7:S;13:S" c0_7          # 192 = 48x4
python3 $G/genr.py 5 65521 x 1 2,2,1 2,1,1,1 "3:S;4:S" c0_3           # 192
python3 $G/genr.py 5 5 x 1 2,2,1 2,1,1,1 "2:S;3:S" c5a                 # 92 = 23x4 (c5b: 2,4  c5c: 3,4)
python3 $G/genr2.py 5 5 x 1 2,2,1 2,1,1,1 "a:S;a+1:S" A1 a^2+a+2       # 184 = 23x8 (A2: a,2a  A3: a,3a+1)
python3 $G/genr2.py 5 5 x 1 3,1,1 2,1,1,1 "a:S;a+1:S" B1 a^2+a+2       # 184 (B3: a,3a+1)
python3 $G/genr.py 5 65521 x 1 3,1,1 2,1,1,1 "7:S;13:S" B0            # 192
python3 $G/genr.py 7 65521 "x^2*(x-1)" 0 2,2,2,1 2,2,2,1 "7:S;13:S" P0   # 192
python3 $G/genr2.py 7 7 "x^2*(x-1)" 0 2,2,2,1 2,2,2,1 "a:S;a+1:S" P1 a^2+1   # 188 = 94x2
python3 $G/genr.py 7 7 "x^2*(x-1)" 0 2,2,2,1 2,2,2,1 "2:S;3:S" P2      # 94
python3 $G/genr.py 5 65521 x 1 2,1,1,1 2,1,1,1 "7:S;13:S;29:S" S0     # 1024 = 256x4
python3 $G/genr2.py 5 5 x 1 2,1,1,1 2,1,1,1 "a:S;a+1:S;2*a:S" S1 a^2+a+2   # 1048 = 131x8
python3 $G/genr.py 5 5 x 1 2,1,1,1 2,1,1,1 "2:S;3:S;4:S" SB            # 400 = 100x4 (B の配置)
python3 $G/genr3.py 5 65521 2,2,1 2,2,1 "1:2,2,1;7:S;13:S" R0         # 160 = 40x4 (222011)
python3 $G/genr3.py 5 5 2,2,1 2,2,1 "1:2,2,1;a:S;2*a+1:S" R1 a^2+a+2   # 120 = 15x8
python3 $G/genr3.py 5 5 2,2,1 2,2,1 "a:2,2,1;1:S;a+3:S" R2 a^2+a+2     # 120
python3 $G/genr3.py 5 65521 2,2,1 2,2,1 "1:S;7:S;13:S;29:S" T0        # 960 = 240x4 (221111)
python3 $G/genr3.py 5 5 2,2,1 2,2,1 "1:S;a:S;a+1:S;2*a:S" T2 a^2+a+2   # 予想 920 = 115x8
