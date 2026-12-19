import sys
# Corrected rule. Compute to N0 only. Zigzag: low at even offsets. Break at first of:
#  (a) next low L-1 used or <=0  -> up instead of down at the high (two ups)
#  (b) from low L at step m, L-(m+1) >0 and unused -> second down
N0 = int(sys.argv[1])
a = [0]; used = {0}
for n in range(1, N0 + 1):
    d = a[-1] - n
    x = d if d > 0 and d not in used else a[-1] + n
    a.append(x); used.add(x)
if a[N0] < a[N0-1]:
    m, L, H = N0, a[N0], a[N0-1]
else:
    m, L, H = N0+1, a[N0]-(N0+1), a[N0]
    if L <= 0 or L in used: print(N0, "no zigzag"); sys.exit()
# simulate only the two derived conditions, never the full rule
seen_low = set()
while True:
    # at step m we are at low L. step m+1: try down from L
    t = L - (m + 1)
    if t > 0 and t not in used and t not in seen_low:
        print(f"N0={N0}: PREDICT (b) double down at n={m+1}, a={t}"); break
    # up to H+1 at m+1; step m+2: down to L-1?
    nl = L - 1
    if nl <= 0 or nl in used:
        print(f"N0={N0}: PREDICT (a) double up at n={m+2}, a={H+1+m+2}"); break
    seen_low.add(L); L, H, m = nl, H + 1, m + 2
