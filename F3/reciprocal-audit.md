# Audit notes for `F3/reciprocal.c` (proof of Lemma res:F3:5 in the paper)

The program is a bounded deterministic certificate generator for the reciprocal criterion
(Lemma res:F3:4). For every q = 4, ..., 512 and every prime 23 <= p < 756 max(q,74) with p > q^2 it
uses c_i = g^{it} (`step` = t, `scale` = s). The routine `run` tries candidates in a fixed order;
its heuristics are not part of the inference: `verify` checks all hypotheses of Lemma res:F3:4 on each
success, and the main loop asserts success for every required pair.

- Trial division enumerates the primes.
- The generator found by `prepare` is checked by iterating its powers through a whole period with no
  early return, so `logs` is the full inverse table.
- `roots` uses 1 <= v <= n/2, one representative of each nonzero pair {v,-v}; a zero table entry
  covers either no root or the unneeded root zero.
- The ratios are exactly g^{ht} for 1-q <= h <= q-1, and for fixed h = j-i the valid indices satisfy
  0 <= i, i+h < q.
- The final two tests use e(b_i/w) = [e(b_i) - e(w)]_n and e(w b_i) = [e(b_i) + e(w)]_n.
- The argument of `wrap` always lies in [-n, 2n); the reduced remainder of a signed product is taken
  before applying `wrap`.
- 32-bit `int` with the indicated 64-bit products: 512 * 387072 < 2^31, all products of two field
  residues or logarithms use 64 bits, and the stamp increases at most 10000 times per pair. The only
  intentional unsigned wraparound is the candidate generator.

Output (q, count at p = 1 mod 4, count at p = 3 mod 4; then total and maximum successful trial index):

```
4 2827 2844
8 2822 2839
16 2806 2819
32 2747 2760
64 2554 2561
128 3705 3710
256 5456 5459
512 4925 4919
55753 219
```
