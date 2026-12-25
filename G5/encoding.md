# G5/short_block.py: data encoding and output

Supports Lemma `res:G5:2` (orders 70, 98, 242: four blocks with a short block).

## Encoding

The long blocks are numbered 0, 1, 2 and the short block 3. The element x of block i is stored as
`i*q + x`, with `0 <= x < q`, or `0 <= x < t` for i = 3. The tuple returned by `parameters`
consists of q, t, r, c, D, B, a dictionary for P when needed, and the four internal operations.
Negative indices on a length-three list or tuple implement the wrap from 0 to 2 when subtracting
one. `maps[row].index(delta)` implements the inverse of the injection D_i on its image, not a
lookup of D_i(delta).

- Order 70: G = Z/18. Each D_i lists the complement of {0,12}, and B_i lists the complement of
  {0,6}. The values of P at 0, 12 are 0, 6, so P(h) - h gives 0, 12. The internal operation
  `inner18` relabels the two developed rows of the order-18 seed by
  `9j + u -> 2*unit*u + offset*j (mod 18)`. The order-16 operation `inner16` is
  `a + pi(a' - a)` on Z/8 x Z/2 (coded 8i + x) with the cycle data from `G2/certificates.py`;
  it is the same permutation as `seed16` in `G8/balanced_orders.py`.
- Order 98: G = (Z/3)^3, encoded by ternary digits, with addition without carries (`plus`). Each
  line of `patterns` gives the three images of one short-block element. Here B_i = -D_i and
  P_i(h) = -h on the hole set, so P_i(h) - h = h. The order-27 operation is given directly by a
  list of displacements indexed by differences; the short block is `quadratic(17,4,8)`.
- Order 242: G = Z/61. Each D_i lists the complement of {0,1} and B_i lists its image under
  multiplication by 31 = 2^{-1} (mod 61). Here P(0) = 0, P(1) = 31, with P(1) - 1 = -31 (mod 61).

The function `quadratic` uses the first slope on square differences and the second on other
differences. The program verifies the entire table including the internal blocks, and verifies the
Latin conditions directly.

## Checks and output

For every row index the program checks range, idempotence and both the row and the corresponding
column as permutations of the full domain. For an ordered triple `first, mid, last`, `left` is the
row indexed by the first intermediate product, so `left[last]` and
`table[first][table[mid][last]]` are the two bracketings; their equality is compared with the
diagonal predicate for each triple (including the three patterns with exactly two equal entries),
not just counted.

Output (order, ordered triples tested, equalities):

```
70 343000 70
98 941192 98
242 14172488 242
```
