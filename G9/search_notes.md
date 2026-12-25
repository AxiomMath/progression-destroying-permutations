# Search notes for the orders 46, 58, 62

Supports Lemmas `res:G9:2` and `res:G9:3`.

At 46 we searched for a signed coordinate to prevent the two-exception collision of the additive
five-label construction (Lemma `res:H1:6`). Keeping the other coordinate additive lets a single
offset prevent all four ordinary cross coincidences. At 58, 62 we used the first t nonidentity
rotations for the set of b values and the last t reflections for the c values. Every cross pair
fails to commute because a reflection inverts a rotation of odd order. As at orders 30 and 50
(G8/search_notes.md), we paired unused row outputs w with unused column outputs s at the forced
position u = w s^{-1}, tested already defined products and then fitted the multipliers to holes.
For the dihedral construction we used seed 1, at most 10^7 orbit nodes, and at most 200000
boundary steps per attempted ordering of the holes, with at most 100 orderings for each completed
orbit assignment.
