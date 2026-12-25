# What F5/oddmatch.c, F5/oddrow.c and F5/oddverify.c check

Used in the paper in the proofs of Lemma res:F5:8 and Lemma res:F5:9.

## oddmatch.c (Lemma res:F5:8, 67 < p <= 270, s = 3,5,7, 114 groups)
Witnesses are found by local changes of two matching edges, at most 20000 iterations and
120 proposals per iteration. Independently of the scores used to propose changes, each
resulting array is tested for bounds, involutivity, the fixed count and every ordered pair of
distinct first and middle indices, the last index being forced modulo sp. These are all the
required tests, since equality of first and middle forces equality throughout. Primality is
tested by trial division. Total: 97,711,840 ordered tests, all passing.

## oddrow.c (generator, Lemma res:F5:9, 271 <= p <= 3,000,000)
Each witness is encoded by p, then for A and B in order: the multiplier c, the number of
exceptional sites, and those sites paired consecutively. All other nonzero inputs map to c/x.
The generator tries a switch at the B seed violation, chooses the A axis scale so that its
mixed axis violation hits a deleted B site, then collects candidate A cycles and attempts
switches. The search only specifies the witness stream; no completeness property of `gather`,
its square-root algorithm or its crossing filters is assumed. Limits:
2 <= choice < min(p,3000), four scale options, tags scanned from 2 to min(p-1,16000) with at
most 256 accepted tags tried per step. At most 1+3*3*2 = 19 collected entries (`aux` has six
sites), so a row has at most 2+4*19 = 78 sites.

## oddverify.c (independent verifier)
- Primes: a sieve; the exact next prime label is required for every prime in range, and end of
  input is checked.
- Each row: distinct sites including zero, a nonzero square multiplier, closure of the nonzero
  sites under x -> c/x, and exactly one of the two roots of x^2 = c exceptional. Hence the
  complement is closed under inversion with that multiplier, the exceptions pair disjointly,
  and exactly one fixed point remains. Inversion and square testing use Fermat/Euler.
- No marks (`main`): the two strict tests are those of Lemma res:F5:2 for a mixed A point
  against two B backgrounds; one-row backgrounds are safe.
- Exactly one mark (`one`): each marked slot is tried. A mark with ordinate zero is covered by
  transposing the triple. For nonzero ordinate eq:F5:2 is genuinely quadratic; a nonsquare
  discriminant gives no roots, otherwise one root must have X or Z exceptional (zero included)
  and the other root is checked via the sum of roots, double roots included.
- At least two marks (`two`): every pair of slots and ordered pair of marks; the third vector is
  forced and checked to be absent from the complete third graph. The only skip is two identical
  points in a constant pattern (forcing the allowed identical triple); equal B points in mixed
  tests are not skipped. `pattern` applies both checks on all cyclic slot rotations with their
  weights; BBA follows by reversing ABB.
- Arithmetic: each intermediate is reduced before another large product, so 100*(3e6)^2 fits in
  64 signed bits; the square-root shift is at most the 2-adic valuation of p-1; the search uses
  arithmetic mod 2^32 with 64-bit products.

Outcome: all 216,759 primes pass; 10,345,324 exceptional sites in total; largest |A| is 66.
