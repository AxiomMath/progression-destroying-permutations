# G8/balanced_orders.py: data encoding and output

Supports Lemmas `res:G8:2` (order 30) and `res:G8:3` (order 50).

## Order 30

Group Z/7 x| Z/3 with (x,i)(y,j) = (x + 2^i y, i + j), coded 7i + x. The nine tail points are
21 + a, 0 <= a < 9. Data `outputs30`, `entries30`, `tail30`. At position u, a nonnegative output
is f(u) and -1 marks a hole. Entry a of `entries30` is (d_a, c_a, b_a) in that order, and the
decimal digits in each tail row encode local output indices starting at zero. The decoder `build`
implements the defining formula (eq:G8:2).

## Order 50

Dihedral group Z/17 x| Z/2 with (x,i)(y,j) = (x + (-1)^i y, i + j), coded 17i + x. The sixteen
tail points are 34 + a, 0 <= a < 16. The conventions for `outputs50` and `entries50` are the same
as at order 30. The tail is Z/8 x Z/2 coded 8i + x with K(a,a') = a + seed16[a' - a]. This seed
is the permutation `inner16` of `G5/short_block.py`, given here in full and checked again. In the
witness the b_a are the sixteen nonidentity rotations (codes 1..16) and the c_a are the reflections
with codes 18..33.

## Checks and output

The decoder fills each group row by iterating over differences rather than computing inverses.
The separate checker has no group, seed or symmetry inputs; it does not check representatives of
orbits or rely on completeness of search pruning. Every table index after the range test is in
[0, n-1]; the counters satisfy 0 <= hits <= total <= n^3; all checks use exact integers.

Output (order, ordered triples checked, associative triples):

```
30 27000 30
50 125000 50
```
