# G9/label_check.py and G9/prolongations.py: encoding and output

Supports Lemmas `res:G9:1`, `res:G9:2` (order 46) and `res:G9:3` (orders 58, 62).

## label_check.py

Generates the list of label patterns in the proof of Lemma `res:G9:1`, coding the extra point
by 5 and allowing both options (ordinary cross product or exception) on every label difference 1,
without checking coordinate feasibility.

## prolongations.py

`small` implements the order-46 table of Lemma `res:G9:2`: elements of label i in Z/5 with
coordinate (a,b) in Z/3 x Z/3 are coded 9i + a + 3b, and the extra point is 45. The interior
operation is x + P(y - x) with P = (0,3,6,2,7,4,1,8,5).

For 58 and 62 the group of size 42 is coded x + 21i, (x,i) in Z/21 x Z/2, with
(x,i)(y,j) = (x + (-1)^i y, i + j). The tail of length t = 16 or 20 has indices 42 + a. In `decode`
the inputs after `half` are the list f of group outputs with -1 for holes, the holes d_a, the right
multipliers b_a for a tail column and c_a for a tail row, and a permutation for the tail; each list
is indexed from zero. On the tail the operation is a + P(a' - a) in Z/(t/2) x Z/2, encoded with the
first coordinate in the low digit, then shifted by 42. For t = 16 the tail permutation is seed16
(as at order 50); for t = 20 it is the `twenty` permutation of `G6/transversals.py`. These are the
host seeds of `H1/punctured_joins.c`. In the witnesses the b_a are the rotations with codes
1..t and the c_a the reflections with codes 42-t..41.

`verify` is separate from both decoders. It first checks dimensions and range, then the diagonal
and every row and column, and finally compares both bracketings on every ordered triple against
the diagonal predicate. A missing entry, left as -1, fails the range test before nested indexing.
All counters use exact integers.

Output (order, ordered triples tested, equalities):

```
9 729 9
46 97336 46
58 195112 58
62 238328 62
```
