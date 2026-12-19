"""Exhaust a 2x2 counterexample with a genuinely nonlinear TOTAL minimizer."""
from itertools import product, combinations
from fractions import Fraction as Q

def prices(w):
    m=len(w)
    arcs=[(a,(w+w)[i:i+a].count('L')) for i in range(m) for a in range(1,m+1)]
    r=max(a for a,b in arcs if not b)
    h0=Q(m,w.count('L'))
    h=max([h0]+[Q(a-r,b) for a,b in arcs if b])
    return r,h0,h

def check(pair=None):
    w='RRRLRRRLLLLL'
    r,h0,h=prices(w)
    assert (r,h0,h)==(3,2,4)
    # Class with vertical arrivals at odd sites. Clockwise loop from (0,0)
    # heading north. The virtual heading is its opposite.
    sites=((0,0),(1,0),(1,-1),(0,-1))
    # Translate so the checked square is exactly {0,1}^2.
    sites=tuple((x,1+y) for x,y in sites)
    # North into (0,1) is vertical on ODD sites.
    dirs=((0,1),(1,0),(0,-1),(-1,0))
    tab=(0,1,2,3,0,1,2,3,0,0,0,0)
    def field(p):
        return sum(tab[i] for i in p)+(int(p[pair[0]]==p[pair[1]]==9) if pair is not None else 0)
    def score(s):
        z,d,p=s
        return field(p)-(0 if d==z else 4)
    edges={}
    values=set()
    for p in product(range(len(w)),repeat=4):
        for z,(x,y) in enumerate(sites):
            for d in (z,(z+2)%4):
                assert (d%2==0)==((x+y)%2==1)
                before=(z,d,p)
                values.add(score(before))
                e=(d+(1 if w[p[z]]=='R' else -1))%4
                u,v=dirs[e]
                if (x+u,y+v) not in sites: continue
                q=list(p)
                q[z]=(q[z]+1)%len(w)
                after=(sites.index((x+u,y+v)),e,tuple(q))
                assert after[0]==e and score(after)>=score(before)+1
                edges[before]=after
    assert max(values)-min(values)==4*r+h
    if pair is not None:
        def at(a,b):
            p=[0]*4; p[pair[0]]=a; p[pair[1]]=b
            return field(p)
        assert at(9,9)+at(8,8)-at(9,8)-at(8,9)==1
    assert max(field(p) for p in product(range(12),repeat=4)) == 12
    assert min(field(p) for p in product(range(12),repeat=4)) == 0
    def length(s):
        t=0
        while s in edges:
            s=edges[s]
            t+=1
            assert t<=4*r+1
        return t
    assert max(map(length,edges))==4*r+1
    print('base' if pair is None else 'nonlinear sites '+str(pair),w,'odd-vertical:',len(values),'distinct scores,',len(edges),'internal moves,',
          'range',max(values)-min(values),'maximum internal trajectory',4*r+1)
    print('Head minimum',h0,'minimum head at field minimum',h,'field minimum',4*r)
    print('Alternating comparator RLRLRLRLRLRL:',prices('RL'*6))

if __name__=='__main__':
    check()
    for pair in combinations(range(4),2): check(pair)
