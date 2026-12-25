from itertools import product
rows=[[0,2,4,9,3,14,1,10,16,15,17,12,5,8,13,7,6,11],
      [13,7,12,8,15,3,11,14,2,9,6,16,0,17,5,4,1,10]]
def shift(x,t):return 9*(x//9)+(x+t)%9
def host18(x,y):return shift(rows[x//9][shift(y,-x)],x)
def add(x,y,sign=1):return (x+sign*y)%3+3*((x//3+sign*(y//3))%3)
def outer9(x,y):return add(x,[0,3,6,2,7,4,1,8,5][add(y,x,-1)])
def group(x,y):return (x+y)%8+8*((x//8+y//8)%2)
perm=list(range(16))
for cycle in [[8,1,12,15,5,10],[9,14,13,7,11,3,4,6,2]]:
    for x,y in zip(cycle,cycle[1:]+cycle[:1]):perm[x]=y
def host16(x,y):return group(x,perm[group((-x)%8+8*(x//8),y)])
def outer43(x,y):return (x+(3 if pow(y-x,21,43)==1 else 27)*(y-x))%43
data18=[[5,14,3,6,10,13,11,12,2,9,8,7,15,0,1,4,16],
        [11,10,15,0,3,12,14,7,4,1,6,5,9,2,16,13,8],
        [8,2,15,13,6,7,1,16,4,14,5,10,12,11,0,3,9]]
data16=[[2,8,9,3,4,13,5,11,6,10,0,12,14,1,7],
        [9,12,7,14,11,6,4,3,8,2,5,13,1,10,0],
        [7,3,12,11,8,1,10,0,14,4,13,6,5,2,9]]
def check(n,op):
    domain=range(n)
    table=[[op(x,y) for y in domain] for x in domain]
    assert all(sorted(line)==list(domain) for line in table+list(zip(*table)))
    assert all(table[x][x]==x for x in domain)
    for x,y in product(domain,repeat=2):
        left=table[table[x][y]];right=table[x]
        assert all((left[z]==right[b])==(x==y==z) for z,b in enumerate(table[y]))
for q,m,Q,P,vectors in [(17,9,host18,outer9,data18),(15,43,host16,outer43,data16)]:
    check(q+1,Q);check(m,P)
    for i,j in product(range(m),repeat=2):
        if i!=j:
            assert P(i,P(i,j))!=j and P(P(j,i),i)!=j and P(j,P(i,j))!=i
    def disp(vec,left):
        assert sorted(vec)==list(range(q))
        return {(vec[(Q(0,u) if left else Q(u,0))-1]-vec[u-1])%q for u in range(1,q+1)}
    A,B,C=vectors
    assert not (disp(A,1)&disp(C,1) or disp(B,0)&disp(C,0) or disp(A,0)&disp(B,1))
    print(m*q+1,[sorted(disp(v,h)) for v in vectors for h in [1,0]])
    def joined(x,y):
        i,u=divmod(x-1,q);j,v=divmod(y-1,q)
        if x and y and i!=j:return 1+P(i,j)*q+C.index((A[u]+B[v])%q)
        result=Q(u+1 if x else 0,v+1 if y else 0)
        return max(i,j)*q+result if result else 0
    check(m*q+1,joined)
