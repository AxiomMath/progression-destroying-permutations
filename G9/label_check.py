from itertools import product

def options(first,last):
    if first == last == 5: return [(5,'K')]
    if first == 5: return [((last+2)%5,'L')]
    if last == 5: return [((first+3)%5,'R')]
    if first == last: return [(first,'I')]
    return [((first+3*(last-first))%5,'C')] + ([(5,'F')] if (last-first)%5 == 1 else [])

for first,mid,last in product(range(6),repeat=3):
    if first == mid == last: continue
    if next(idx for idx in (first,mid,last) if idx!=5) != 0: continue
    for left,aa in options(first,mid):
        for right,bb in options(mid,last):
            for lhs,cc in options(left,last):
                for rhs,dd in options(first,right):
                    if lhs==rhs: print(first,mid,last,aa+bb+cc+dd)
