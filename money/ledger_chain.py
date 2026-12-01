"""Gold-chain lodge story: 7-link chain, 1 link per night for 7 nights, paid each morning,
lodge owner may give pieces back as change. Each cut = Rs100. Find the minimum cuts."""
from itertools import combinations
def pieces(cuts, n=7):
    out=[1]*len(cuts); seg=0
    for i in range(1,n+1):
        if i in cuts:
            if seg: out.append(seg); seg=0
        else: seg+=1
    if seg: out.append(seg)
    return out
def ok(ps,n=7):
    sums={0}
    for p in ps: sums|={s+p for s in sums}
    return all(k in sums for k in range(1,n+1))
best=None
for c in range(0,7):
    sols=[cs for cs in combinations(range(1,8),c) if ok(pieces(set(cs)))]
    print(c,'cuts:',sols[:4])
    if sols: best=c; break
assert best==1
print('ANSWER: 1 cut = Rs', best*100, pieces({3}))
