from itertools import permutations
for n in (3,5,7):
    for tail in permutations(range(1,n)):
        b = (0,)+tail
        assert any((b[(m-r)%n]+b[(m+r)%n]-2*b[m])%n == 0
                   for m in range(n) for r in range(1,n))
