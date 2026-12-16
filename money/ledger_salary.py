"""Anil: 1000/day x10. Seena: 10 on day 1, doubling daily. Who got more and by how much?"""
a=s=0; w=10; rows=[]
for d in range(1,11):
    a+=1000; s+=w; rows.append((d,a,w,s)); w*=2
for r in rows: print(r)
assert rows[4][1]==5000 and rows[4][3]==310
assert all(r[1]>r[3] for r in rows[:9])          # Anil ahead on every day until day 9
assert a==10000 and s==10230; print('ANSWER: Seena, by', s-a)
