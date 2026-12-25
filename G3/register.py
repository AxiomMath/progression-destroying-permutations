from math import isqrt
def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
window=set(range(9,1935))
primes={n for n in range(3,968) if prime(n)}
B={2*p for p in primes}&window
D={2*p*r for p in primes for r in primes if p<=r<2*p}&window
assert (len(B),len(D))==(161,33)
guaranteed=window-B-D-{11,12,15,40,42,44,56,66,77,88,90,110}|{1}
pairs={(16,q) for q in primes if 89<=q<=263}|{(19,q) for q in primes|{121}
       if 101<=q<=401}|{(20,137),(20,233),(23,181)}
def affine(pairs,known):
    return {m*q+t for m,q in pairs for t in known if t<=q}&window
E=affine(pairs,guaranteed)
assert E&B=={1478,1502,1726,1766,1814,1822} and E&D=={1702,1798,1886}
additional={346,466,478,514,562,622,634,694,706,778,802,818,
 838,862,886,898,934,982,998,1006,1018,1042,1082,1114,
 1126,1138,1142,1154,1174,1186,1198,1202,1214,1226,1234,1282,
 1286,1294,1306,1318,1322,1346,1354,1366,1382,1402,1418,1438,
 1454,1514,1522,1538,1546,1574,1594,1618,1622,1642,1646,1658,
 1678,1706,1714,1718,1754,1762,1774,1858,1874,1882,1894,1906,1934}
assert len(additional)==73 and additional<=B-E
known=guaranteed|E|additional|{18}
pairs.update({(19,q) for q in [59,61,67,71,73,79,83,89,97]}|
             {(16,59),(16,67),(20,89)})
for expected in [{90,1178,1334,1406,1426,1922},set()]:
    products={a*b for a in known for b in range(3,min(a,1934//a)+1)}
    extra=(products|affine(pairs,known))-known
    assert extra==expected
    known.update(extra)
known.add(646)
assert (len(B-known),len(D-known))==(82,23)
print(sorted(B-known),sorted(D-known))
large={2*p*r for p in primes for r in primes if p<=r<2*p and r>=13}&D
assert len(large-known)==17
assert D-known-large-{154}=={30,50,70,98,242}
