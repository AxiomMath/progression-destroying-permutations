# Search notes: choice of the boundary permutations at orders 30 and 50

Supports Lemmas `res:G8:2`, `res:G8:3` (and, by the same method, `res:G9:3`).

We first chose the value sets of the two boundary permutations so that no cross pair commutes. We
then paired the remaining row values w with the remaining column values s in the Latin condition
(eq:G8:3). Each pairing forces the unique difference u = w s^{-1}, since u^{-1} w = s. Repeated
differences are discarded, and the unused differences are the holes. This permits early tests with
both products in G, before trying bijections of holes with the two boundary sets. For the tail
search, for instance, K(a,a') cannot be an index j for which any of

    b_j = b_a b_{a'},   c_j = c_{a'} c_a,   d_j = c_a^{-1} d_{a'},   d_j = d_a b_{a'}

holds. The first two follow from the two-tail rows of Lemma `res:G8:1`. The other two follow by
testing (a, 1_G, d_{a'}) and (1_G, d_a, a'), respectively.

The node counts below include the initial and terminal depths and refer to the successful searches
only. Group indices are in [0,20] or [0,33], tail indices in [0,8] or [0,15]; the only negative
output marker is -1, tested before use as a group index. The pairing masks use at most bit 20 in
the first search and bit 16 in the second; the fill masks use at most bit 15. The node counters
were signed 64-bit integers, increasing from zero and below 130,000.

- At 30 the successful sets in the integer encoding were {2,3,4,5,6,7,8,14,17} for b and
  {10,11,12,13,15,16,18,19,20} for c. The deterministic orbit search used 1,146 pairing nodes,
  reaching 57 complete pairings; the boundary search used 1,393 nodes, reaching 50 complete
  assignments. Tail relabelling used 128,318 nodes. Its three trial displacement lists over
  componentwise addition on Z/3 x Z/3 (low digit first) were 036274185, 048526731, 057832416,
  using the same difference convention as the order-16 seed. No random seed was used.
- At 50 the orbit search fixed f(0) = 0, f(1) = 18 in the integer encoding and left 18 as a hole.
  It used 116 pairing nodes to reach the partial map. A preliminary boundary fit took 24 nodes and
  was discarded; the final search retained that partial map and seed16, trying the holes
  2, 3, ..., 16, 18 in order and then the listed order of `entries50`. The latter was obtained by
  descending Fisher-Yates on the first fifteen positions, with `rand() % (idx+1)` and seed 1.
  Right-multiplier assignments for b used 74,331 recursive nodes over the two orders, followed by
  19 nodes for the successful c fit. The listed order itself suffices for decoding.
