from itertools import product
from math import isqrt

def prime(num):
    return num >= 2 and all(num % div for div in range(2,isqrt(num)+1))

def quadratic(size,left,right):
    squares = {num*num % size for num in range(1,size)}
    return lambda row,col: (row+(col-row)*(
        left if (col-row)%size in squares else right))%size

def cycles(base,parts):
    perm = {0:0}
    for part in parts:
        perm.update(zip(part,part[1:]+part[:1]))
    def add(first,second,sign=1):
        return ((first+sign*second)%base +
                base*((first//base+second//base)%2))
    return lambda row,col: add(row,perm[add(col,row,-1)])

tables = {
 16:cycles(8,[[8,1,12,15,5,10],[9,14,13,7,11,3,4,6,2]]),
 17:quadratic(17,4,8), 19:quadratic(19,5,6),
 20:cycles(10,[[10,4],[1,11,16],[2,14,12,19,6,15,3,5,18,9],[13,17],[7,8]]),
 21:cycles(21,[[1,2],[3,8,17,13,19,9,6,4,12,16,10,20,15,18,11],[5,7,14]]),
 23:quadratic(23,3,9),
 24:cycles(12,[[12,15,7,19,18,2,3,13,6,8,5,9,22,1],[14,4,10,17,11,20,16,23,21]])}
for size,op in tables.items():
    domain = range(size)
    for row in domain:
        assert op(row,row)==row
        assert {op(row,col) for col in domain} == set(domain)
        assert {op(col,row) for col in domain} == set(domain)
    assert sum(op(op(xx,yy),zz)==op(xx,op(yy,zz))
               for xx,yy,zz in product(domain,repeat=3)) == size

rows = [(0,1,3),(1,2,4),(3,2,5),(0,4,5)]
def patterns(width):
    def outputs(first,second):
        return {tables[size](first,second) for size in (width,width+1)
                if max(first,second)<size}
    dets,ratios = [],set()
    for xx,yy,zz in product(range(width+1),repeat=3):
        for aa,bb in product(outputs(xx,yy),outputs(yy,zz)):
            for ww in outputs(aa,zz) & outputs(xx,bb):
                word = (xx,yy,zz,aa,bb,ww)
                if len(set(word))==1: continue
                same = [row for row in rows if word[row[0]]==word[row[1]]]
                if not same:
                    dets.append(word)
                else:
                    only, = same
                    outside = [next(set(row) for row in rows if row!=only and pos in row)
                               for pos in only]
                    item = (word[only[0]],) + tuple(word[next(iter(first & second))]
                        for first,second in zip(outside,outside[1:]+outside[:1]))
                    assert item[0]!=width and len(set(item))==4
                    ratios.add(item)
    return dets,ratios

def slopes(mod):
    squares = {num*num%mod for num in range(1,mod)}
    non = next(num for num in range(1,mod) if num not in squares)
    for left in range(2,mod):
        for right in range(left+1,mod):
            if left*right%mod not in squares or (left-1)*(right-1)%mod not in squares:
                continue
            psi = [num*(left if num in squares else right)%mod for num in range(mod)]
            if all((psi[mid]+psi[(end-psi[mid])%mod]
                   -psi[(mid+psi[(end-mid)%mod])%mod])%mod
                   for mid in (1,non) for end in range(mod)):
                return left,right
    raise AssertionError(mod)

def check(mod,state,dets,ratios):
    coeffs = slopes(mod)
    values = []
    for index in range(len(dets)):
        state = state*16807%2147483647
        for offset in range(mod):
            new = (state+offset)%mod
            if new in values: continue
            vec = values+[new]
            if any(((vec[ww]-vec[aa])*(vec[bb]-vec[xx])*(vec[zz]-vec[yy])
                   -(vec[ww]-vec[xx])*(vec[bb]-vec[yy])*(vec[zz]-vec[aa]))%mod==0
                   for xx,yy,zz,aa,bb,ww in dets[index]): continue
            if any(((vec[dd]-vec[hh])*(vec[vv]-vec[uu])
                   -coef*(vec[dd]-vec[uu])*(vec[vv]-vec[hh]))%mod==0
                   for dd,uu,vv,hh in ratios[index] for coef in coeffs): continue
            values = vec
            break
        else: return False,state
    return True,state

primes = [num for num in range(3,60001,2) if prime(num)]
seeds = {
 16:{89:1323464561,97:1946828231,101:1379521167,103:1882522251,
     109:1544374108,113:1930257123},
 19:{101:1218662301,103:1691475301,107:1216329114,109:1894513084,
     113:635343268,127:1966002871},
 20:{137:1115453013,233:1}, 23:{181:59711440}}
fields = {16:[num for num in primes if 89<=num<=263],
          19:[num for num in primes if 101<=num<=1503],
          20:[137,233],23:[181]}
for width,mods in fields.items():
    dets,ratios = patterns(width)
    degree = max(width+sum(word.count(idx) for word in dets)
                 +2*sum(idx in word for word in ratios) for idx in range(width+1))
    print(width,len(dets),len(ratios),degree)
    def split(items):
        return [[word for word in items if max(word)==idx] for idx in range(width+1)]
    dets,ratios = split(dets),split(ratios)
    for mod in mods:
        assert prime(mod)
        state = seeds[width].get(mod,1)
        for attempt in range(50):
            success,state = check(mod,state,dets,ratios)
            if success: break
        else: raise AssertionError((width,mod))

def minus(first,second):
    return (first-second)%11 + 11*((first//11-second//11)%11)
def times(first,second):
    aa,bb = divmod(first,11)
    cc,dd = divmod(second,11)
    return 11*((aa*dd+bb*cc)%11)+(bb*dd-aa*cc)%11
def plus(first,second):
    return minus(first,minus(0,second))
square = {times(num,num) for num in range(1,121)}
def fieldop(first,second):
    diff = minus(second,first)
    return plus(first,times(diff,11 if diff in square else 32))
domain = range(121)
for row in domain:
    assert fieldop(row,row)==row
    assert {fieldop(row,col) for col in domain}==set(domain)
    assert {fieldop(col,row) for col in domain}==set(domain)
assert sum(fieldop(fieldop(xx,yy),zz)==fieldop(xx,fieldop(yy,zz))
           for xx,yy,zz in product(domain,repeat=3))==121
vec = [88,86,2,8,64,83,25,28,111,24,94,57,47,55,105,50,31,118,95,113]
assert len(set(vec))==20 and set(vec)<=set(domain)
def diff(idx,jdx): return minus(vec[idx],vec[jdx])
dets,ratios = patterns(19)
for xx,yy,zz,aa,bb,ww in dets:
    assert times(times(diff(ww,aa),diff(bb,xx)),diff(zz,yy)) != \
           times(times(diff(ww,xx),diff(bb,yy)),diff(zz,aa))
for dd,uu,vv,hh in ratios:
    for coef in (11,32):
        assert times(diff(dd,hh),diff(vv,uu)) != times(coef,times(diff(dd,uu),diff(vv,hh)))
fields[19].append(121)
assert primes[-1]>58837
assert all(19*nxt+79<=20*prev for prev,nxt in zip(primes,primes[1:]) if prev>=401)
def family(size):
    if size%4!=2: return 0
    half = size//2
    if prime(half): return 1
    for div in range(3,isqrt(half)+1,2):
        if half%div==0 and prime(div) and prime(half//div) and half//div<2*div:
            return 2
    return 0
def known(size):
    return size==1 or (size>=9 and not family(size) and
        size not in {11,12,15,40,42,44,56,66,77,88,90,110})
covered = {width*mod+tail for width,mods in fields.items() for mod in mods
           if mod<=401 for tail in range(1,mod+1) if known(tail)}
for kind in (1,2):
    missing = [size for size in range(10,19*401+79,4)
               if family(size)==kind and size not in covered]
    print(kind,len(missing),max(missing),missing if kind==2 else missing[-20:])
