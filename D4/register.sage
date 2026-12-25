from sage.all import GF, prime_range
from math import isqrt, prod
from itertools import permutations

def cases(bound):
    for prime in prime_range(5,bound):
        order = int(prime)
        while order < bound:
            yield order
            order *= int(prime)

def inspect(order):
    field = GF(order, 'v')
    elems = list(field)
    zero,one = field(0),field(1)
    anchor,third = field(3),one/3
    base = {zero,third,2*third,one,anchor/2,anchor}
    omit = base | {field(num)/den for num,den in
        [(-3,2),(-3,5),(3,7),(3,4),(5,4),(12,7),(5,1),(10,1),
         (11,1),(12,1)] if field(den)}
    squares = {item*item for item in elems}
    strict = [item for item in elems if all(test not in squares for test in
        ((3-item)*(3-9*item),3*(3-item),(3-item)*(27-item),-item*(3-item)))]
    delta = 1 if field(-3) in squares else -1
    signs = {zero:delta,third:delta,anchor:-delta,field(27):delta}
    def weight(item):
        return prod(1+sgn*(0 if item==root else 1 if item-root in squares else -1)
                    for root,sgn in signs.items())
    mass = sum(weight(root) for root in signs)
    assert mass <= (4 if len(signs)==3 else 16)
    assert sum(map(weight,elems)) == mass+2**len(signs)*len(strict)
    assert sum(map(weight,elems)) >= order+1-(1 if len(signs)==3 else 5)*isqrt(4*order)
    assert len(set(strict)&base)<=1
    seed = {item:one/item if item else one for item in elems}
    seed[one] = zero
    def swapped(graph,left,right):
        result = graph.copy()
        result[left],result[right] = graph[right],graph[left]
        return result
    def clean(graph,sites):
        for site in sites:
            for other in elems:
                if site == other: continue
                if graph[other]+graph[2*site-other] == 2*graph[site]: return False
                if graph[site]+graph[2*other-site] == 2*graph[other]: return False
        return True
    def full(graph):
        assert set(graph.values()) == set(elems)
        if field.degree() == 1:
            images = [int(graph[field(idx)]) for idx in range(order)]
            assert all((images[left]+images[(2*mid-left)%order]-2*images[mid])%order
                       for mid in range(order) for left in range(order) if left!=mid)
        else:
            for mid in elems:
                assert all(graph[left]+graph[2*mid-left]!=2*graph[mid]
                           for left in elems if left!=mid)
    choices = [item for item in strict if item not in omit]
    if not choices: print('empty',order,strict,flush=True)
    dead = []
    found = False
    for partner in choices:
        first = swapped(seed,anchor,partner)
        assert clean(first,[anchor,partner])
        for item in choices:
            second = one/item
            if second in base or second==partner: continue
            last = swapped(first,third,second)
            if clean(last,[third,second]):
                if not found: full(last)
                found = True
                break
        else: dead.append(partner)
    if dead: print('dead',order,dead,flush=True)
    if order == 1307:
        assert field(15) in choices and one/610 in strict and field(610) not in base
        full(swapped(swapped(seed,anchor,field(15)),third,field(610)))
    if order == 41: full(swapped(swapped(seed,anchor,field(40)),third,field(36)))
    return len(choices),len(dead),int(found)

for order in (5,7):
    assert all(any((perm[left]+perm[(2*mid-left)%order]-2*perm[mid])%order==0
                   for mid in range(order) for left in range(order) if left!=mid)
               for perm in permutations(range(order)))
results = [inspect(order) for order in cases(1308)]
print(len(results),list(map(sum,zip(*results))))
