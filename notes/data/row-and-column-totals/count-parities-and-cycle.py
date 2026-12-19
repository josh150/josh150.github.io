"""Two ways to sample the 4x4 site ant. All counts are exact integers."""
from fractions import Fraction
from collections import Counter
def face(x,y,d):
 dx,dy=(0,1,0,-1)[d],(-1,0,1,0)[d]
 return ((2*x-dx-dy-1)//2%4,(2*y-dy+dx-1)//2%4)
O=face(0,0,0)
V=[(i,j) for i in range(4) for j in range(4) if (i+j)%2==0]
edges=[(face(x,y,(x+y)%2),face(x,y,2+(x+y)%2)) for y in range(4) for x in range(4)]
assert len({frozenset(e) for e in edges})==16 and set(sum(edges,()))==set(V)
time,entry=Counter(),Counter()
# Sum over marked edges. The only allowed endpoints are O and the current face H.
for mask in range(1<<16):
 odd={O}
 ways=1
 for i,e in enumerate(edges):
  if (mask>>i)&1:odd.symmetric_difference_update(e)
  else:ways*=4
 if len(odd)!=1:continue
 h,=odd
 time[h]+=4*ways
 # An outgoing crossing takes phase 3 (one of four unmarked) or 4 (the only marked phase).
 # Every such transition is counted exactly once at its destination.
 for i,e in enumerate(edges):
  if h in e:entry[e[1-e.index(h)]]+=ways if (mask>>i)&1 else ways//4
assert sum(time.values())==71399282500
# Independent spin calculation using 1+w*s_u*s_v at w=1/4, scaled by 4 per edge.
spin=Counter()
for bits in range(1<<8):
 s={v:1-2*((bits>>i)&1) for i,v in enumerate(V)}
 weight=1
 for u,v in edges:weight*=4+s[u]*s[v]
 for h in V:spin[h]+=weight*s[O]*s[h]
assert all(spin[h]*4==time[h]*256 for h in V)
for h in V:
 adj=[e[1-e.index(h)] for e in edges if h in e]
 assert 5*4*entry[h]==4*time[h]+sum(time[v] for v in adj)
def show(name,count):
 f=Fraction(count[O],sum(count.values()))
 print(name,count[O],sum(count.values()),f,'%.8f'%float(f))
show('sector time',time)
show('sector arrival',entry)
# Count the blank cycle until the exact pose and every phase return to initial values.
x=y=d=0
grid=[0]*16
time.clear();entry.clear()
for t in range(1,13001):
 time[face(x,y,d)]+=1
 i=y*4+x
 a=grid[i]
 grid[i]=(a+1)%5
 d=(d+(1 if a<3 else -1))%4
 x=(x+(0,1,0,-1)[d])%4
 y=(y+(-1,0,1,0)[d])%4
 if a>=3:entry[face(x,y,d)]+=1
 if x==y==d==0 and not any(grid):break
else:raise AssertionError('cycle not found')
assert t==12860
show('blank time',time)
show('blank arrival',entry)
