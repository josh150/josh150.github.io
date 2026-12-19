"""Direct count on 4x4: all states in the singleton sector with the blank row/column charges. No characters, no transfer matrices."""
import itertools
from collections import Counter,defaultdict
L=4; face=lambda x,y:(x%4,y%4); F={f:i for i,f in enumerate((x,y) for y in range(4) for x in range(4) if (x+y)%2==0)}
def ends(x,y): return (F[face(x-1,y-1)],F[face(x,y)]) if (x+y)%2==0 else (F[face(x,y-1)],F[face(x-1,y)])
def half(y0):
    out=defaultdict(Counter)
    S=[(x,y) for y in(y0,y0+1) for x in range(4)]
    for ph in itertools.product(range(5),repeat=8):
        V=[0]*4;W=[0,0];b=0
        for (x,y),p in zip(S,ph):
            e=1 if (x+y)%2==0 else -1; V[x]+=e*p; W[y-y0]-=e*p
            if p==4:
                i,j=ends(x,y); b^=(1<<i)^(1<<j)
        out[tuple(w%5 for w in W)][tuple(v%5 for v in V),b]+=1
    return out
A,B=half(0),half(2); tot=home=0
corner=[(0,0),(1,0),(1,1),(0,1)]
for (fx,fy),h in F.items():
    for a,b in corner:
        x,y=(fx+a)%4,(fy+b)%4
        V=[1,0,0,0];W=[0]*4            # blank start: ant on even site in column 0
        if (x+y)%2==0: V[x]-=1
        else: W[y]-=1
        V=[v%5 for v in V];W=[w%5 for w in W]; need=(1<<F[0,0])^(1<<h)
        P,Q=A[W[0],W[1]],B[W[2],W[3]]
        n=sum(c*Q.get((tuple((V[i]-v[i])%5 for i in range(4)),b^need),0) for (v,b),c in P.items())
        tot+=n; home+=n*(h==F[0,0])
print('class size',tot,'home states',home,'fraction',home/tot)
assert (tot,home)==(966740,307160)
