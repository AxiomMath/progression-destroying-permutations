import math, re, tarfile, sys
from collections import Counter
from hashlib import sha256

assert __debug__
with tarfile.open(sys.argv[1], 'r:gz') as source:
    def read(name, digest):
        assert source.getnames().count(name) == 1
        raw = source.extractfile(name).read()
        assert sha256(raw).hexdigest() == digest
        return raw.decode('ascii').splitlines()
    code = read('CheckCode.txt',
                '6daeded1c6943aaae18481e4a1426cc833065323b3eb77feda3aff3cd4d47dc5')
    lines = read('Database.txt',
                 '040bfff8872db691fbc2978dad77b065064cc86d760a2346e562bae4b14103da')

primes = [num for num in range(2, 1307)
          if all(num % div for div in range(2, math.isqrt(num)+1))]
assert len(primes) == 213 and primes[4] == 11 and primes[-1] == 1303
assert len(lines) == 219 and lines[1] == lines[211] == lines[213] == lines[218] == ''
assert [row.split()[0] for row in lines[214:218]] == ['5^2','5^3','7^2','7^3']

def passes(table, anchors):
    prime = len(table)
    for step in range(1, prime):
        for site in anchors:
            near = table[(site+step) % prime]
            if (2*near-table[site]-table[(site+2*step) % prime]) % prime == 0:
                return False
            if (2*table[site]-table[(site-step) % prime]-near) % prime == 0:
                return False
    return True

def replay(prime, third, seed, corrected=False):
    bad = [0, third, 2*third, 1, 3*pow(2,-1,prime), 3]
    for first in range(prime):
        if first in bad:
            continue
        stage = seed.copy()
        stage[3], stage[first] = pow(first,-1,prime), third
        if passes(stage, (3, first)):
            break
    else:
        return None, None
    bad.append(first)
    for second in range(prime):
        if second in bad:
            continue
        final = stage.copy()
        final[third], final[second] = pow(second,-1,prime), 3
        if passes(final, (third if corrected else 3, second)):
            return first, second
    return first, None

def endpoints(table):
    prime = len(table)
    half = (prime+1)//2
    hits = []
    for left in range(prime):
        for right in range(left+1, prime):
            mid = ((left+right)*half) % prime
            if (table[left]+table[right]-2*table[mid]) % prime == 0:
                hits.append((left, mid, right))
    return hits

def through(table, sites):
    prime = len(table)
    hits = set()
    for site in sites:
        for other in range(prime):
            if other == site:
                continue
            for left, mid in ((site,other), (other,site)):
                right = (2*mid-left) % prime
                if (table[mid]-table[left]) % prime == (table[right]-table[mid]) % prime:
                    hits.add((min(left,right),mid,max(left,right)))
    return hits

def show(triple):
    return ','.join(map(str, triple))

def is_ap(triple, prime):
    left, mid, right = triple
    return len(set(triple)) == 3 and (mid-left) % prime == (right-mid) % prime

false_rows, no_repair, hist = [], [], Counter()
pairs = changed = 0
print('line p y z verdict classes input image fixed_z')
for line, prime in enumerate(primes[4:], 3):
    third = pow(3,-1,prime)
    seed = [1,0] + [pow(num,-1,prime) for num in range(2,prime)]
    replayed = replay(prime, third, seed)
    if re.fullmatch(r'False +'+str(prime), lines[line-1]):
        assert replayed == (None,None)
        false_rows.append(prime)
        print(line, prime, '- - False - - - -')
        continue
    record = re.fullmatch(r'True +(\d+) +(\d+) +(\d+) +\{(\d+(?:,\d+)*)\}', lines[line-1])
    assert record and int(record[1]) == prime
    first, second = int(record[2]), int(record[3])
    assert replayed == (first,second)
    stored = list(map(int, record[4].split(',')))
    assert len(stored) == prime and sorted(stored) == list(range(prime))
    stage = seed.copy()
    stage[3], stage[first] = stage[first], stage[3]
    assert not through(stage, (3,first))
    assert {3,first}.isdisjoint({third,2*third % prime,1})
    final = stage.copy()
    final[third], final[second] = final[second], final[third]
    assert stored == final
    hits = endpoints(stored)
    pairs += prime*(prime-1)//2
    hist[len(hits)] += 1
    assert set(hits) == through(final, (third,second))
    assert passes(final, (3,second)) and passes(final, (third,second)) == (not hits)
    for triple in hits:
        image = tuple(final[num] for num in triple)
        assert is_ap(triple, prime) and is_ap(image, prime)
        assert third in triple and 3 not in triple and second not in triple
    fixed_first, fixed = replay(prime, third, seed, True)
    assert fixed_first == first
    if fixed is None:
        no_repair.append(prime)
    else:
        alternate = stage.copy()
        alternate[third], alternate[fixed] = alternate[fixed], alternate[third]
        assert not through(alternate, (third, fixed))
        assert not endpoints(alternate)
        changed += fixed != second
    if hits:
        assert fixed != second
        print(line, prime, first, second, 'invalid', len(hits), show(hits[0]),
              show([stored[num] for num in hits[0]]), fixed if fixed is not None else '-')
    else:
        assert fixed == second
        print(line, prime, first, second, 'valid 0 - -', fixed)
print('false', false_rows, 'pairs', pairs, 'hist', sorted(hist.items()), file=sys.stderr)
print('no_repair', no_repair, 'changed', changed, file=sys.stderr)
assert false_rows == [11,13,29,31] and pairs == 54831621
assert hist == {0:44, 1:60, 2:54, 3:47} and no_repair == [17] and changed == 160
