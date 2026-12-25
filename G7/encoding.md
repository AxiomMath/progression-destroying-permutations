# G7/joint_verifier.py: data encoding, smoke test and output

Supports Lemmas `res:G7:1` (order 22) and `res:G7:2` (orders 74, 86, 94, 106, 122).

## Order 22

Elements (a,i) of Z/7 x Z/3 are coded 7i + a and the fixed point by 21. The functions `small` and
`check` build the table T(g, g*y) = g*f[y] from the row f displayed in the paper and test both
Latin conditions, the diagonal and the range, and compare the identity with the diagonal predicate
on all 10,648 triples.

## Orders 74 to 122

Each line in `records` is q in decimal followed by nine strings encoding
r, c, D_0, D_1, D_2, f_0, f_1, f_2, f_short, one base-36 digit per entry. Three long blocks x_i
(i mod 3) and one short block a are numbered iq + x and 3q + a. On a single block of size s with
seed f the operation is x + f[y - x] in its coordinates. The list B is the increasing list of
codes b in G with 2b not in the hole set H = {0, ..., q-t-1}; the ordering is by the integer
codes, not by the codes of the doubles. Each D_i is a permutation of G \ H indexed by short
elements. The program reconstructs the full table, checks its dimensions, range, idempotence, rows
and columns, and tests every ordered triple. In `build`, negative list indices implement reduction
modulo 3 for the predecessor of label 0.

## Smoke test

`smoke` first tests the checker on an order-19 seed (the cyclic table `row19`, checked
independently here), on a repeated entry in that seed, and on
an idempotent Latin operation failing the triple test. The last operation, 2x - y (mod 19),
associates for example at (0,1,0), since 4x - 2y - z = 2x - 2y + z when x = z.

## Output

Output (order, triples, equalities):

```
19 6859 19
22 10648 22
74 405224 74
86 636056 86
94 830584 94
106 1191016 106
122 1815848 122
```

Excluding the smoke test this is 48,312 table entries and 4,889,376 triple tests, with 504
diagonal hits. The test compares the predicate triple by triple, not only its total.
