# Format of the matching certificates in F4/matchings.py

Used in the paper in the proof of Lemma res:F4:3 (the 114 explicit solutions).

Each key of `table` gives the cyclic factor orders of the group, e.g. `(3,3,)` is C_3 x C_3.
Elements are indexed lexicographically from zero, coordinates in least residues.
At odd order the element zero is fixed. Each successive number in the list is paired with
the least index not yet paired; the resulting matching is the involution.
The list is a certificate; it does not describe how it was found.

`F4/matchings.py` checks the whole permutation, involutivity, the fixed count, and every
ordered choice of first and middle term with unequal entries (no ordering filter on the
endpoints). Expected output: `114 2870798` (groups, ordered progression tests).
