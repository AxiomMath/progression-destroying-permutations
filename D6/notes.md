# D6: how the replacement register and the selection program work

Used in Section 7.7 of the paper (Theorem res:D6:1, Lemma res:D6:3).

## replacement_register.py

- Each whitespace-separated entry is `p,y` or `p,y,a,b`. It denotes sigma = (3 y) or (a b)(3 y), with the rightmost factor acting first, and g = sigma f sigma^{-1}. This relabels both coordinates of every point (x, f(x)); it is not a swap of outputs alone.
- Trial division gives the prime keys. Comparing the list with the increasing keys catches duplicates, omissions, reordering and extra orders.
- `labels` starts at the identity and left-composes each transposition, so `row[labels[num]] = labels[val]` takes sigma(x) as input and sigma(f(x)) as output. For x not in {0,1} the product test finds the unique inverse. Sorting the row checks its range and multiplicities, and a lookup checks the involution identity.
- An ordered AP (u, m, v) has the unique step r = m-u = v-m and is nonconstant exactly when r != 0. Both signs of r are tested. The verifier raises an error on any survivor and uses no structural fact about the edits and no character test.
- Output (also in README):

```
209 11 1303 109665250 498292
ad3f8bb68f466f3c47701a2915cb7cb1d57d06be070dd226396c6694f8f090ee
```

  These are the number of primes, the first and last prime, the number of ordered tests (sum of p(p-1)), and then the length and SHA-256 digest of the image lists in increasing prime order. Each list is encoded as `p:v0,v1,...` followed by one line feed.

## selection.py

- `orders` is a sieve: it marks multiples of each newly found prime starting at its square. `orders` and `select` take no data from the register.
- If A is nonempty, test at most |A| diagonal candidates in increasing order, using modular inverses and the two output swaps rather than a relabelling. For s = h, k check (v, s, 2s-v) and (s, v, 2v-s) for every v != s.
- If A is empty, try all (3 y) with 0 <= y < p, y != 3, in increasing order. If needed, then try (a b)(3 y) with 0 <= a < b < p in lexicographic (y, a, b) order over the same y range; the two transpositions may overlap. That is at most (p-1)(1 + C(p,2)) candidates. These rows ignore strict eligibility and test all sites. Each search stops at its first success and raises an error if exhausted; exhausting this family would prove nothing about nonexistence.
- Output after the replacement register's two lines:

```
fallback 11 []
fallback 13 [10]
fallback 17 []
fallback 29 [8, 12]
fallback 31 []
rank 37 2 26
fallback 41 []
rank 71 2 23
rank 409 2 24
matched 209
```

  The lists on `fallback` lines are T, not A. At 29, 8 = 3/4. Only ranks greater than one are printed.
