from itertools import product
R = [[0,2,4,9,3,14,1,10,16,15,17,12,5,8,13,7,6,11],
     [13,7,12,8,15,3,11,14,2,9,6,16,0,17,5,4,1,10]]
def shift(x,t): return 9*(x//9)+(x+t)%9
def op(x,y): return shift(R[x//9][shift(y,-x)],x)
S = range(18)
for x in S:
    assert op(x,x)==x
    assert {op(x,y) for y in S}=={op(y,x) for y in S}==set(S)
for x,y,z in product(S,repeat=3):
    assert (op(op(x,y),z)==op(x,op(y,z))) == (x==y==z)
