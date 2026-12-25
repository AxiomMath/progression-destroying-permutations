images = {
    3: [13,14,4,1,15,2,5,3,17,12,10,9,6,11,16,7,8,0],
    5: [26,39,30,8,35,3,36,49,34,4,10,1,9,47,45,15,14,7,29,31,
        32,11,43,23,20,44,25,13,28,40,2,18,46,42,17,33,41,27,24,
        6,22,0,48,19,12,21,38,5,16,37],
    7: [23,25,38,44,94,49,12,46,82,90,84,70,92,62,0,63,27,24,19,
        80,69,8,97,60,17,87,29,18,9,78,74,88,21,66,86,73,6,26,85,
        71,47,11,33,81,61,14,65,53,39,57,43,83,50,15,13,72,64,30,
        52,5,79,20,22,48,68,41,35,42,1,4,91,2,45,55,32,95,76,89,
        31,37,3,58,77,28,7,56,34,96,16,40,67,36,54,51,75,59,10,93]
}
for prime, perm in images.items():
    square = prime**2
    def last(first, middle):
        high = first // square
        inner = (2*(middle//prime) - first//prime) % prime
        low = (2*middle - first) % prime
        return high*square + inner*prime + low
    domain = range(2*square)
    assert sorted(perm) == list(domain)
    assert all(perm[last(first,middle)] != last(perm[first],perm[middle])
               for first in domain for middle in domain if first != middle)
