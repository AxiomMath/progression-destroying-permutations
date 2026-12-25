# Types left for a direct check in Lemma res:F7:6

For 1 <= d <= 10 and odd abelian H with 2^d < |H| < 2^(d+1), these are the types
that remain after (a) the case |H| = 2^d + 1, (b) subgroup splitting along a divisor a
with 2^floor(log2 a) * 2^floor(log2(|H|/a)) = 2^d, and (c) the cyclic-subgroup test
(largest invariant factor n_r >= 2(|H| - 2^d)), before any use of Lemmas res:F7:4 and
res:F7:5. A tuple (n_1, ..., n_r) denotes C_{n_1} x ... x C_{n_r} with n_1 | ... | n_r.
F7/port_witnesses.cpp enumerates them and constructs and checks a witness for each.

| d    | tuples |
|------|--------|
| 1-4  | none |
| 5    | (7,7) |
| 6    | (5,15) |
| 7    | (7,21), (13,13) |
| 8    | (7,49), (7,7,7) |
| 9    | (23,23), (3,3,63), (3,3,3,21), (9,63), (5,115), (11,55), (5,125), (5,5,25), (5,5,5,5), (25,25), (7,91), (29,29), (31,31) |
| 10   | (3,3,3,39), (19,57), (3,3,123), (5,5,45), (5,15,15), (15,75), (7,161), (5,235), (13,91), (11,121), (11,11,11), (7,203), (7,217) |

Total: 32 types.
