# D4: how register.sage tests the strict two-swap construction

Used in Section 7.4 of the paper (Lemma res:D4:6).

- Loop: every prime 5 <= p < 1308 and then each of its powers below 1308, with no duplicates (224 fields). The nonprime orders are 25, 125, 625, 49, 343, 121, 169, 289, 361, 529, 841, 961.
- `squares` holds the squares of the whole field, zero included, so its complement is exactly the set of strict nonsquares. T is the set of u for which none of the four entries of D(u) is in `squares`, and A = T \ S.
- `clean`: at a changed input s and every v != s, test (v, s, 2s-v) and (s, v, 2v-s). Up to reversal this covers every role of s, including triples through several changed sites. By Lemma res:D4:1, after the first swap the untouched triples need no further test beyond the allowed old triple, which contains h.
- Every admissible first choice y in A is tested. The program breaks only when it finds a successful extension w in A with z = 1/w not in E u {y}.
- `full`: for every successful field, check bijectivity and all final ordered midpoint equalities for one witness.
- Output markers: `empty` (A empty: exactly q = 5, 7, 11, 13, 17, 29, 31, 41) and `dead` (an unextendible first choice: never printed).
- Final line `224 [8237, 0, 216]`: fields, admissible (field, first parameter) pairs, unextendible choices, successful fields.
- Separate checks: (y, z) = (15, 610) at 1307 (only 1/610 in T needs checking), and the edits (40, 36) at 41, which pass the AP test although they do not satisfy the strict signs.
