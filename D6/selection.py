from itertools import combinations

def orders():
    composite = set()
    for num in range(2, 1307):
        if num not in composite:
            composite.update(range(num*num, 1307, num))
            if num > 7:
                yield num

def choices(mod):
    def frac(num, den):
        return num * pow(den, -1, mod) % mod
    banned = {0, frac(1,3), frac(2,3), 1, frac(3,2), 3,
              frac(-3,2), frac(-3,5), frac(3,7), frac(3,4),
              frac(5,4), frac(12,7), 5, 10, 11 % mod, 12 % mod}
    squares = {num*num % mod for num in range(mod)}
    strict = []
    for arg in range(mod):
        diff = 3-arg
        tests = (diff*(3-9*arg), 3*diff, diff*(27-arg), -arg*diff)
        if all(val % mod not in squares for val in tests):
            strict.append(arg)
    return strict, [arg for arg in strict if arg not in banned]

def conjugate(row, left, right):
    new = row.copy()
    new[left], new[right] = new[right], new[left]
    return [right if val == left else left if val == right else val for val in new]

def passes(row, sites):
    mod = len(row)
    for site in sites:
        for other in range(mod):
            if other == site:
                continue
            if (row[other]+row[(2*site-other)%mod]-2*row[site]) % mod == 0:
                return False
            if (row[site]+row[(2*other-site)%mod]-2*row[other]) % mod == 0:
                return False
    return True

def select(mod):
    strict, allowed = choices(mod)
    pool = range(mod)
    seed = [1, 0] + [pow(num, -1, mod) for num in range(2, mod)]
    if allowed:
        third = pow(3, -1, mod)
        for rank, arg in enumerate(allowed, 1):
            inv = pow(arg, -1, mod)
            row = seed.copy()
            row[3], row[arg] = row[arg], row[3]
            row[third], row[inv] = row[inv], row[third]
            if passes(row, (third, inv)):
                if rank > 1:
                    print('rank', mod, rank, arg)
                return (mod, arg), row
    else:
        print('fallback', mod, strict)
        for arg in pool:
            if arg != 3:
                row = conjugate(seed, 3, arg)
                if passes(row, pool):
                    return (mod, arg), row
        for arg in pool:
            if arg != 3:
                base = conjugate(seed, 3, arg)
                for left, right in combinations(pool, 2):
                    row = conjugate(base, left, right)
                    if passes(row, pool):
                        return (mod, arg, left, right), row
    raise ValueError(('no recipe', mod))

generated = []
for mod in orders():
    key, row = select(mod)
    generated.append(key)
    if row != tables[mod]:
        raise ValueError(('image mismatch', mod))
if generated != recipes:
    raise ValueError('recipe mismatch')
print('matched', len(generated))
