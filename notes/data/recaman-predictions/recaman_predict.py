import sys
# Phase 1: run Recaman to N0 only, find the zigzag in progress at N0 (or next start),
# and PREDICT its end from the used set alone. No computation past N0.
N0 = int(sys.argv[1])
a = [0]; used = {0}
for n in range(1, N0 + 1):
    d = a[-1] - n
    x = d if d > 0 and d not in used else a[-1] + n
    a.append(x); used.add(x)
# a[N0] state. Was last step a down?
last_down = a[N0] < a[N0 - 1]
if last_down:
    L = a[N0]; n_next_down = N0 + 2
else:
    L = a[N0] - (N0 + 1)  # the next down's target, if it succeeds
    n_next_down = N0 + 1
    if L <= 0 or L in used:
        print("next step is not a down; no zigzag in progress"); sys.exit()
    L += 1  # so that "next low" = L-1 below is uniform
# lows so far end at L (already taken, if last_down); next lows are L-1, L-2, ...
below = [u for u in used if u < L]
U = max(below)  # 0 is in used
k = L - 1 - U  # number of further successful downs
# derive the step index where the first failed down happens
n_fail = n_next_down + 2 * k
print(f"N0={N0} a[N0]={a[N0]} low walk at {L}, nearest used below = {U}")
print(f"PREDICT: {k} more successful downs; first failed down at n={n_fail}; a[{n_fail}] = a[{n_fail-1}]+{n_fail}")
print(f"PREDICT: a[{n_fail-1}] = {a[N0] + (n_fail-1-N0)//2 if (n_fail-1-N0)%2==0 else 'odd-offset'} (high walk +1 per pair)")
