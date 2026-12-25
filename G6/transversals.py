from itertools import product
from functools import lru_cache
from array import array

assigned = [10,14,22,26,34,38,46,58,62,74,82,86,94,106,118,122,134,142,146,158,166,178,194,206,218,254,262,278,302,314,326,386,394,398,422,446,458,482,542,554,614,662,674,734,758,794,842,878,914,974]
residual = [10,14,22,26,34,38,46,58,62,74,86,94,106,122]
basic = [
 (82,9,9,3,6),(118,9,13,3,9),(134,7,19,5,6),(142,7,19,5,6),
 (218,7,31,5,20),(254,11,23,3,9),(262,9,29,3,11),(302,7,43,3,27),
 (314,7,43,3,27),(386,9,41,3,11),(394,7,53,3,32),(422,7,59,4,21),
 (446,7,61,3,22),(482,7,67,3,45),(542,7,73,5,13),(554,7,79,3,43),
 (662,9,71,3,25),(674,9,73,5,13),(734,7,103,3,57),(758,7,107,4,37),
 (794,7,109,3,9),(842,9,89,3,19),(878,11,79,3,43),(914,7,127,6,58),
 (974,7,139,3,73)]
records = [(n,m,q,u,v,1,[1]*m,0,[]) for n,m,q,u,v in basic]+[
 (146,7,19,5,6,8,[1,8,7,9,15,3,5],1,[1,10]),
 (158,7,20,0,0,0,[],0,[]),
 (166,9,17,4,8,11,[1,10,12,12,1,1,10,10,12],0,[]),
 (178,7,23,3,9,2,[1,2,4,3,6,16,9],1,[12,18,19]),
 (194,7,25,5,22,3,[1,3,4,4,2,2,1],1,[3,4]),
 (206,7,27,2,10,19,[1,19,22,20,14,24,4],1,[2,5,13]),
 (278,7,37,2,13,29,[1,29,27,30,19,17,12],1,[8,12,19]),
 (326,7,43,3,27,3,[1,35,21,4,11,41,16],0,[]),
 (398,7,53,2,48,6,[1,13,25,7,38,16,49],1,[1,15]),
 (458,7,61,2,53,41,[1,41,34,42,14,46,56],1,[2,31]),
 (614,11,53,2,48,9,[1,9,28,10,37,17,47,13,11,38,24],1,[5,12,18,31,32])]

def matrix(n,op):
    return [[op(i,j) for j in range(n)] for i in range(n)]

def latin(table):
    values=list(range(len(table)))
    for i,row in enumerate(table):
        assert row[i]==i and sorted(row)==values
        assert sorted(line[i] for line in table)==values

def mnq(table):
    latin(table)
    for i,j in product(range(len(table)),repeat=2):
        left,right=table[table[i][j]],table[i]
        for k,b in enumerate(table[j]):
            assert (left[k]==right[b])==(i==j==k)
    return table

@lru_cache(None)
def arithmetic(q):
    if q==20:
        plus=matrix(q,lambda x,y:(x+y)%10+10*((x//10)^(y//10)))
        return plus,None
    p,d,red={9:(3,2,2),25:(5,2,2),27:(3,3,4)}.get(q,(q,1,0))
    def add(x,y):return sum((x//p**j+y//p**j)%p*p**j for j in range(d))
    plus=matrix(q,add)
    def mul(x,y):
        if d==1:return x*y%q
        out=0
        while y:
            for _ in range(y%p):out=plus[out][x]
            y//=p
            hi,x=divmod(x*p,q)
            for _ in range(hi):x=plus[x][red]
        return out
    return plus,matrix(q,mul)

@lru_cache(None)
def quadratic(q,u,v):
    plus,times=arithmetic(q)
    squares={times[i][i] for i in range(q)}
    f=[times[i][u if i in squares else v] for i in range(q)]
    return mnq(matrix(q,lambda x,y:plus[x][f[plus[x].index(y)]]))

def tail(t):
    if t==1:return [[0]]
    if t==18:
        rows=[[0,2,4,9,3,14,1,10,16,15,17,12,5,8,13,7,6,11],
              [13,7,12,8,15,3,11,14,2,9,6,16,0,17,5,4,1,10]]
        def shift(x,d):return 9*(x//9)+(x+d)%9
        return mnq(matrix(18,lambda x,y:shift(rows[x//9][shift(y,-x)],x)))
    return quadratic(t,*{9:(3,6),13:(2,5),17:(4,8),19:(5,6),23:(3,9),
                         25:(5,22),27:(2,10),31:(5,20),41:(3,11)}[t])

def layout(m):
    if m==9:
        lines='568204713 038472165 713064582 542601837 186350724 327846051 264785310 850217643 401538276 675123408'
        A,*P=[list(map(int,line)) for line in lines.split()]
    else:
        f={7:[0,3,6,2,5,1,4],11:[0,3,5,1,8,10,2,6,9,4,7]}[m]
        P=matrix(m,lambda i,j:(i+f[(j-i)%m])%m)
        A=[(i+1)%m for i in range(m)]
    latin(P)
    B=[P[i][A[i]] for i in range(m)]
    C=[B[A.index(j)] for j in range(m)]
    assert sorted(A)==sorted(B)==list(range(m)) and all(i!=a for i,a in enumerate(A))
    def outputs(i,j):
        if i==m:return [m if j==m else C[j]]
        if j==m:return [B[i]]
        return [P[i][j]]+([m] if j==A[i] else [])
    words=[]
    for i,j,k in product(range(m+1),repeat=3):
        if i==j==k:continue
        for a,b in product(outputs(i,j),outputs(j,k)):
            for w in set(outputs(a,k))&set(outputs(i,b)):
                if m not in (i,j,k,a,b,w):
                    pairs=((i,j),(a,k),(j,k),(i,b))
                    assert all(x!=y for x,y in pairs)
                    words.append(pairs)
                elif i==k==m:assert j<m and a==C[j] and b==B[j] and w<m
                elif a==m:assert i<m and j==k==A[i] and b==j and w==B[i]
                else:assert b==m and i==j<m and k==A[i] and a==i and w==B[i]
    assert len(words)=={7:42,9:87,11:132}[m]
    return P,A,B,C,words

def offsets(m,q,A,words,plus):
    E={(i,A[i]):0 for i in range(m)}
    def valid(word):
        a,b,c,d=word
        return plus[E[a]][E[b]]!=plus[E[c]][E[d]]
    for i,j in product(range(m),repeat=2):
        if i==j or j==A[i]:continue
        E[i,j]=0
        todo=[w for w in words if (i,j) in w and all(pair in E for pair in w)]
        for value in range(q):
            E[i,j]=value
            if all(map(valid,todo)):break
        else:raise ValueError('offset')
    assert all(map(valid,words))
    return E

def twenty():
    plus,_=arithmetic(20)
    f=[0]*20
    for cycle in [[10,4],[1,11,16],[2,14,12,19,6,15,3,5,18,9],[13,17],[7,8]]:
        for x,y in zip(cycle,cycle[1:]+cycle[:1]):f[x]=y
    H=mnq(matrix(20,lambda x,y:plus[x][f[plus[x].index(y)]]))
    def pack(a,b):return (5*(a%2)+6*b)%10+10*(a//2)
    def low(x):return x%2+2*(x//10)
    R=[pack([0,2,3,1][low(x)],2*x) for x in range(20)]
    maps=['0123']*4+['0132','0321','0213']
    D=[[pack(int(maps[i][low(a)])^[0,0,0,0,0,1,3][i],
             1+[1,2,4,3,1,2,3][i]*a) for a in range(18)] for i in range(7)]
    return H,R,D

def build(record):
    n,m,q,u,v,r,scale,bias,omit=record
    t=n-m*q
    assert 1<=t<=q
    plus,times=arithmetic(q)
    P,A,B,C,words=layout(m)
    E=offsets(m,q,A,words,plus)
    K=tail(t)
    if q==20:H,R,D=twenty()
    else:
        H=quadratic(q,u,v)
        R=times[r]
        codes=[a for a in range(1,q) if a not in omit][:t]
        D=[[plus[times[l][a]][bias] for a in codes] for l in scale]
    Q=list(range(q))
    assert sorted(R)==Q and sorted(plus[x][R[x]] for x in Q)==Q
    assert len(D)==m and all(len(row)==len(set(row))==t for row in D)
    for x,y in product(Q,repeat=2):
        if x!=y:
            delta=plus[x].index(y)
            assert plus[H[x][y]][R[delta]]!=x
            assert H[x][y]!=plus[y][R.index(delta)]
    assert all(R[plus[x][y]]==plus[R[x]][R[y]] for x,y in product(Q,repeat=2))
    def right(i,x,a):return plus[x][plus[R[x]][D[i][a]]]
    def left(a,j,y):return plus[y][R.index(plus[D[A.index(j)][a]].index(y))]
    for i,a,b in product(range(m),range(t),range(t)):
        if B[C[i]]==C[B[i]]:
            assert right(C[i],left(a,i,0),b)!=left(a,B[i],right(i,0,b))
    def op(x,y):
        i,z=divmod(x,q);j,w=divmod(y,q)
        if i==j:return i*q+(K if i==m else H)[z][w]
        if i==m:return q*C[j]+left(z,j,w)
        if j==m:return q*B[i]+right(i,z,w)
        if j==A[i]:
            d=plus[R[z]].index(w)
            if d in D[i]:return m*q+D[i].index(d)
        return q*P[i][j]+plus[plus[z][w]][E[i,j]]
    direct=matrix(n,op)
    latin(direct)
    return direct,(n,m,q,t,H,K,plus,P,A,E,R,D)

def rebuild(n,m,q,t,H,K,plus,P,A,E,R,D):
    start=m*q
    square=[[-1]*n for _ in range(n)]
    for i,j in product(range(m),repeat=2):
        for x,y in product(range(q),repeat=2):
            if i==j:value=q*i+H[x][y]
            else:value=q*P[i][j]+plus[x][plus[E[i,j]][y]]
            square[q*i+x][q*j+y]=value
    for label in range(m):
        for code,translation in enumerate(D[label]):
            new=start+code
            for point in range(q):
                row=q*label+point
                col=q*A[label]+plus[translation][R[point]]
                old=square[row][col]
                assert 0<=old<start and square[row][new]==square[new][col]==-1
                square[row][new]=square[new][col]=old
                square[row][col]=new
    for a,b in product(range(t),repeat=2):square[start+a][start+b]=start+K[a][b]
    return square

if __name__=='__main__':
    yes=sorted(rec[0] for rec in records)
    no=[]
    assert len(set(assigned))==len(assigned)==50
    assert sorted(yes+no+residual)==assigned
    print(yes,len(yes),len(no),len(residual),sum(n**3 for n in yes))
    with open('tables.bin','wb') as out:
        assert array('H').itemsize==2
        for record in sorted(records):
            direct,ingredients=build(record)
            square=rebuild(*ingredients)
            assert square==direct
            array('H',[len(square)]).tofile(out)
            for row in square:array('H',row).tofile(out)
