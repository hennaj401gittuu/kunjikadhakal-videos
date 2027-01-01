"""Hard Malayalam Riddles #12 - every answer checked in code (unique)."""
import datetime, itertools
# R1 wind-up 12-hour alarm clock: bed 8 PM, alarm set to 9 (meaning 9 AM) -> rings first at 9 PM
t = 20*60; rings = None
for m in range(t+1, t+24*60):
    if (m // 60) % 12 == 9 and m % 60 == 0: rings = m; break
assert (rings - t) == 60; print('R1 sleep minutes', rings - t)
# R2 100 customers, 70 tea, 80 vada: minimum both (everyone bought at least one? not needed: min over all allocations)
best = min(b for b in range(0, 71) if (70 - b) + (80 - b) + b <= 100); assert best == 50; print('R2 min both', best)
# R3 boat 10 km/h still water, current 2 km/h, 24 km up then back
up = 24/(10-2); down = 24/(10+2); assert up + down == 5.0; print('R3 hours', up + down, 'naive', 48/10)
# R4 squares in a 4x4 grid
n = 4; sq = sum((n-k+1)**2 for k in range(1, n+1))
cnt = sum(1 for k in range(1, n+1) for x in range(n-k+1) for y in range(n-k+1)); assert sq == cnt == 30; print('R4 squares', cnt)
# R5 1 Jan 2027 is Friday -> 1 Jan 2029
assert datetime.date(2027, 1, 1).weekday() == 4 and datetime.date(2029, 1, 1).weekday() == 0; print('R5 Monday')
# R6 'I am twice as old as you were when I was as old as you are now'; sum 63
sols = [(m, y) for m in range(1, 63) for y in range(1, m) if m + y == 63 and m == 2*(y - (m - y))]
assert sols == [(36, 27)], sols; print('R6', sols)
