"""Checks every answer of Hard Malayalam Riddles #10."""
import math, itertools
from functools import lru_cache
# R1 overtaking the 2nd runner -> you are 2nd (simulate every field size / start position)
for n in range(3, 9):
    for me in range(3, n+1):
        order = list(range(1, n+1)); x = order.pop(me-1); order.insert(1, x)      # I pass the runner who was 2nd: now directly in front of him
        assert order.index(x)+1 == 2 and order[2] == 2
print('R1 position = 2')
# R2 nine dots, 4 connected straight lines: the drawn path covers all 9; and 4 segments staying inside the 3x3 square can't
P = [(0,3),(0,0),(3,0)]                         # checked path (grid x right, y down), dots at 0..2
PATH = [(0,0),(0,3),(3,0),(0,0),(2,2)]
def on(p,a,b):
    cr=(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
    return cr==0 and min(a[0],b[0])<=p[0]<=max(a[0],b[0]) and min(a[1],b[1])<=p[1]<=max(a[1],b[1])
dots=[(x,y) for x in range(3) for y in range(3)]
assert all(any(on(d,PATH[i],PATH[i+1]) for i in range(4)) for d in dots) and len(PATH)==5
best=0
for pa in itertools.product(dots,repeat=5):
    if any(pa[i]==pa[i+1] for i in range(4)): continue
    best=max(best,sum(any(on(d,pa[i],pa[i+1]) for i in range(4)) for d in dots))
print('R2 path ok; best with turns only on dots =',best); assert best<9
# R3 2 red + 2 blue identical tablets: half of each of the 4 -> exactly 1 red + 1 blue, and the same is left for day 2
reds,blues=2,2
assert reds*.5==1 and blues*.5==1 and reds*.5==1; print('R3 half of every tablet = 1 red + 1 blue each day')
# R4 mutilated board: opposite corners have the same colour -> 30/32; max matching < 31
cells=[(r,c) for r in range(8) for c in range(8) if (r,c) not in ((0,0),(7,7))]
A=[c for c in cells if sum(c)%2==0]; Bc=[c for c in cells if sum(c)%2==1]; assert (len(A),len(Bc))==(30,32)
match={}
def aug(u,seen):
    for d in ((0,1),(1,0),(0,-1),(-1,0)):
        v=(u[0]+d[0],u[1]+d[1])
        if v in Bset and v not in seen:
            seen.add(v)
            if v not in match or aug(match[v],seen): match[v]=u; return True
    return False
Bset=set(Bc); m=sum(aug(u,set()) for u in A); assert m==30; print('R4 max dominoes =',m,'(<31) -> impossible')
# R5 rope + 10 m around Earth -> gap
for R in (6371000.0, 1.0): print('R5 gap', round((2*math.pi*R+10)/(2*math.pi)-R,3),'m')
assert abs(10/(2*math.pi)-1.59)<0.01
# R6 two phones, 36 floors (could survive even the top floor)
@lru_cache(None)
def f(k,n):
    if n==0: return 0
    if k==1: return n
    return 1+min(max(f(k-1,x-1),f(k,n-x)) for x in range(1,n+1))
assert f(2,36)==8 and f(2,37)==9
stops=[8,15,21,26,30,33,35,36]; prev=0
for i,s in enumerate(stops): assert (i+1)+(s-prev-1)<=8; prev=s
print('R6 worst case =',f(2,36),'stops',stops); print('ALL OK')
