# G6/transversals.py and G6/check_tables.c: data, encoding, independent checks

Supports Lemma `res:G6:3` (the 36 orders of the transversal construction, Lemmas `res:G6:1`,
`res:G6:2`).

## Data and encoding

The program uses zero-based labels and coordinates. It supplies all parameters and implements the
tests. The three label widths 7, 9, 11 give respectively 42, 87, 132 projected words avoiding the
tail label, counted as distinct ordered sextuples, with constant-label inputs omitted. `layout`
enumerates all input labels and possible intermediate labels independently, then intersects final
sets, exactly as in the definition of a projected word. `offsets` sets e_{i,A(i)} = 0 and uses
the first admissible value in numerical order at each remaining off-diagonal pair in row-major
order, testing all words whose four offsets are now known. It rechecks every final inequality.

Each record has fields (n, m, q, u, v, r, lambda, h, O), with t = n - mq. Except at q = 20, G is
represented by base-p digits of length d, with componentwise addition mod p. For q = 9, 25, 27
these are (p,d) = (3,2), (5,2), (3,3); for the other q there is one digit mod q. `times`
multiplies as polynomials in X with the least significant digit constant and respectively
X^2 = 2, X^2 = 2, X^3 = X + 1 in those three cases; in the one-digit case it is modular
multiplication. The square set consists of all z*z; the operation `quadratic` is x + c(y - x)
with c = u on squares and c = v otherwise. R multiplies by r. Take the first t positive codes less
than q not in O, giving s_a in increasing order, and use D_i(a) = lambda_i * s_a + h.

For 158 = 7*20 + 18, `twenty` instead uses G = Z/10 x Z/2, coded k + 10b. The cycle list is the
difference permutation for H (fixing zero). For the endomorphism and injections, `low` reads
(k mod 2) + 2b, and `pack` combines this two-bit component with k mod 5 by the Chinese remainder
formula. The order-18 tail uses the two rows of the order-18 seed. All these tables, including all
other tails, are tested directly by `mnq`, which scans all ordered triples. `build` checks the
permutations, homomorphism, injections, both inequalities in test (3), and all of test (4).
Subtraction in G is implemented by finding a position in a row of `plus`.

## Independent full checks

`build` evaluates the formulas of Lemma `res:G6:1` directly, while `rebuild` constructs the old
square and moves symbols along transversals without evaluating U, V or using inverse maps. The two
constructions share the seed data and offsets, not their implementation of the extension, and they
agree entrywise. An independent test takes the second construction and checks every diagonal,
row, column and ordered triple without projection or symmetry reductions. The partition test
compares the sorted concatenation of the order lists against the literal assigned list, checking
that the latter has 50 distinct members; this also tests disjointness. Totals:

| quantity | value |
|---|---|
| positive tables | 36 |
| ordered triples scanned | 6,203,688,944 |
| associative triples (all diagonal) | 15,404 |
| other associative triples | 0 |

For the C check each table is encoded as its order followed by its entries in row-major order,
as unsigned 16-bit words, and tested by `G6/check_tables.c`. The independent counts are again 36,
6,203,688,944 and 15,404.
