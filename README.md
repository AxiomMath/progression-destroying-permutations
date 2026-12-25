# Programs for the finite verifications on progression-destroying permutations

These are the programs that carry out the finite checks in two papers: “Permutations destroying arithmetic progressions in finite abelian groups” and “Cyclotomic orthomorphisms and the spectrum of maximally nonassociative quasigroups”. Each file is reproduced byte for byte from the earlier version of the work that printed them in full. Each paper names each program by its path in this repository and quotes the output its argument relies on. The directory names are labels only; [VERIFY.md](VERIFY.md) gives, for each program, the result and section of the paper it supports, how to run it, and the output it must print.

## Requirements

- Python 3.12 (the reference implementation uses 3.12.15), standard library only
- A C compiler (`gcc`), and `g++` with `-std=c++20` for the two C++ programs
- SageMath for `D4/register.sage`
- `curl` and network access for `D5/run.sh`, which downloads the arXiv source of Elkies–Swaminathan (arXiv:1601.07541v3)

Commands are run from the repository root unless the command itself changes directory. Scripts that compile or read files by bare name must be run from their own directory, as shown.

## Notes

- `F1/arc_tables.py` defines `check(size, deficit, text)`. The four tables it checks, D(4,1), D(4,2), D(8,1) and D(8,5), are printed in the first paper, and each is checked by one call of `check`.
- `D6/selection.py` uses `tables` and `recipes` from `D6/replacement_register.py`. Run it as `cat D6/replacement_register.py D6/selection.py | python3 -`.
- `D5/register.txt` is the complete register of prime-field rows used in the first paper. `D5/run.sh` writes the same data to a file named `register`, and the paper gives its SHA-256 digest.

## Index

### B2: Latin tables and the sets of certified orders

**`B2/order18.py`**: Builds the balanced Latin table of order 18 from its two base rows and checks idempotence, the row and column permutation property and that associativity holds exactly on constant triples, supporting the order-18 case of the spectrum theorem in the second paper.

- Run: `python3 B2/order18.py`

### D4: Strict signs in the two swaps

**`D4/register.sage`**: For every field of characteristic greater than 3 and order at most 1307, tests every admissible first swap and its extensions under the strict sign conditions, and checks the explicit witnesses at 41 and 1307, proving the result listed for it in VERIFY.md.

- Run: `sage -python D4/register.sage`
- Expected output:

  ```
  224 [8237, 0, 216]
  ```

**`D4/small_orders.py`**: Shows by exhaustion that no AP-destroying permutation of C_5 or C_7 exists and checks explicit AP-destroying permutations of C_p for p = 11, 13, 17, 29, 31, 41, completing the result listed for it in VERIFY.md.

- Run: `python3 D4/small_orders.py`

### D5: The prime tables and their defects

**`D5/run.sh`**: Downloads the arXiv source archive of Elkies–Swaminathan (1601.07541v3), runs D5/audit.py on it to write the prime-field register, and prints the digest of the register.

- Run: `cd D5 && sh run.sh`

**`D5/audit.py`**: Checks the digests of Database.txt and CheckCode.txt in the source archive, re-derives the selected parameters from the source predicates, counts the surviving progressions in every stored table and recomputes the corrected second choices, proving the result listed for it in VERIFY.md; the register goes to standard output.

- Run: `run by D5/run.sh (reads the arXiv source archive es.tgz that the script downloads)`
- Expected output:

  ```
  false [11, 13, 29, 31] pairs 54831621 hist [(0, 44), (1, 60), (2, 54), (3, 47)]
  no_repair [17] changed 160
  ```

**`D5/register.txt`**: The complete prime-field register written by D5/audit.py: for each prime row of Database.txt the parameters, verdict, number of surviving classes, a first survivor with its image and the corrected second choice of the result listed for it in VERIFY.md.


### D6: Conjugation and the replacement tables

**`D6/replacement_register.py`**: Expands the 209 conjugation recipes of the replacement register and checks that each permutation is an involution with one fixed point destroying every nonconstant progression modulo p, proving the result listed for it in VERIFY.md.

- Run: `python3 D6/replacement_register.py`
- Expected output:

  ```
  209 11 1303 109665250 498292
  ad3f8bb68f466f3c47701a2915cb7cb1d57d06be070dd226396c6694f8f090ee
  ```

**`D6/selection.py`**: Regenerates every recipe of the replacement register from the strict selection rule and the fallback conjugation search and compares it with the stored recipes and image lists, proving the result listed for it in VERIFY.md; it reuses the tables and recipes defined in D6/replacement_register.py.

- Run: `cat D6/replacement_register.py D6/selection.py | python3 -`
- Expected output:

  ```
  209 11 1303 109665250 498292
  ad3f8bb68f466f3c47701a2915cb7cb1d57d06be070dd226396c6694f8f090ee
  fallback 11 []
  fallback 13 [10]
  fallback 17 []
  fallback 29 [8, 12]
  fallback 31 []
  rank 37 2 26
  fallback 41 []
  rank 71 2 23
  rank 409 2 24
  matched 209
  ```

### F1: Torsion and the first interval

**`F1/arc_tables.py`**: Checks the arc tables D(4,1), D(4,2), D(8,1), D(8,5) printed in the proof of the result listed for it in VERIFY.md: every cell is a valid arc, no arc repeats, and every row and column uses each source and target exactly once.

- Run: `python3 F1/arc_tables.py`

**`F1/square_certificates.py`**: Checks explicit AP-destroying permutations of C_2 x C_p^2 for p = 3, 5, 7, the remaining cases of the result listed for it in VERIFY.md.

- Run: `python3 F1/square_certificates.py`


### F3: Filters and the last finite strip

**`F3/wrap_filter.py`**: Builds the permutation pi of C_756 from the lists first, second, last, checks that it destroys all nonconstant progressions, and computes the potentials F_s for every unit r with their maximum span, proving the result listed for it in VERIFY.md.

- Run: `python3 F3/wrap_filter.py`
- Expected output:

  ```
  216 37
  ```

**`F3/direct_witnesses.py`**: Checks explicit good permutations of C_2^2 x C_p for p = 17, 19, the two direct cases of the result listed for it in VERIFY.md.

- Run: `python3 F3/direct_witnesses.py`

**`F3/reciprocal.c`**: For every prime 23 <= p < 756 max(q,74) with p > q^2 and q = 4, ..., 512, searches deterministically for data satisfying the reciprocal criterion of the result listed for it in VERIFY.md and verifies all its hypotheses, proving the remaining cases of the result listed for it in VERIFY.md.

- Run: `gcc -O3 -o /tmp/reciprocal F3/reciprocal.c && /tmp/reciprocal`
- Expected output:

  ```
  4 2827 2844
  8 2822 2839
  16 2806 2819
  32 2747 2760
  64 2554 2561
  128 3705 3710
  256 5456 5459
  512 4925 4919
  55753 219
  ```

### F4: Symmetric repairs on odd supports

**`F4/sigma_survivors.py`**: For the involutions sigma of C_3, C_5, C_7 in the proof of the result listed for it in VERIFY.md, lists the nonconstant progressions preserved by sigma and checks that they are exactly the stated ones.

- Run: `python3 F4/sigma_survivors.py`

**`F4/small_primes.py`**: Enumerates all permutations of C_n fixing zero for n = 3, 5, 7 and checks that each preserves a nonconstant progression, the obstruction for a lone small prime in the result listed for it in VERIFY.md.

- Run: `python3 F4/small_primes.py`

**`F4/matchings.py`**: Expands the 114 direct matching certificates for the result listed for it in VERIFY.md and checks that each is an AP-destroying involution with the required fixed count.

- Run: `python3 F4/matchings.py`
- Expected output:

  ```
  114 2870798
  ```

### F5: Odd cores and the classification

**`F5/run.sh`**: Compiles and runs F5/oddmatch.c, then compiles F5/oddrow.c and F5/oddverify.c, generates the reciprocal rows for 271 <= p <= 3,000,000 and verifies them, for the result listed for it in VERIFY.md.

- Run: `cd F5 && sh run.sh`

**`F5/oddmatch.c`**: Constructs one-fixed-point AP-destroying involutions of C_{sp} for s = 3, 5, 7 and primes 67 < p <= 270 by local search and checks each by all 97,711,840 ordered tests, proving the result listed for it in VERIFY.md; it prints the number of groups and of tests.

- Run: `gcc -O3 -o /tmp/oddmatch F5/oddmatch.c && /tmp/oddmatch`

**`F5/oddrow.c`**: Generates, for each prime 271 <= p <= 3,000,000, a pair of reciprocal rows with one fixed point each, as required by the result listed for it in VERIFY.md, and writes them to standard output, for the result listed for it in VERIFY.md.

- Run: `gcc -O3 -o /tmp/oddrow F5/oddrow.c && /tmp/oddrow 271 3000000 > /tmp/oddfull`

**`F5/oddverify.c`**: Reads the rows written by F5/oddrow.c and checks independently, for every prime in range, every hypothesis of the result listed for it in VERIFY.md, proving the result listed for it in VERIFY.md; it prints the number of primes, the total number of exceptional sites and the largest |A| (216759, 10345324, 66 in the text).

- Run: `run by F5/run.sh after F5/oddrow.c (reads its output)`

### F7: Symmetric sets and matching windows

**`F7/port_witnesses.cpp`**: Enumerates the 32 odd abelian types left by the subgroup splitting for 1 <= d <= 10 and constructs and checks a fixed-point-free AP-destroying involution of E_d x H on each, completing the result listed for it in VERIFY.md.

- Run: `g++ -std=c++20 -O3 -o /tmp/port_witnesses F7/port_witnesses.cpp && /tmp/port_witnesses`

### F8: Directed bijections and large ratios

**`F8/two_labels.py`**: Checks the image lists for two labels and 2 <= b <= 7, the base cases Q = 2 of the result listed for it in VERIFY.md.

- Run: `python3 F8/two_labels.py`

**`F8/least_spans.c`**: Builds the Chinese-remainder permutation P of C_12096, checks that it is a bijection destroying every nonconstant AP (including step of order two), and computes for each unit r the least span of partial sums over c in {3,7,...,63}, giving 3456 unit remainders with largest least span 200.

- Run: `gcc -O3 -o /tmp/least_spans F8/least_spans.c && /tmp/least_spans`

**`F8/tiles.py`**: Checks every within-block midpoint condition of the result listed for it in VERIFY.md for the two tiles used in tests S and T, with parameters (35,33) and (33,31).

- Run: `python3 F8/tiles.py`

**`F8/fit_inequality.py`**: Verifies in integers the fit inequality of test T at Q=16384 for each level j=0,...,11.

- Run: `python3 F8/fit_inequality.py`

**`F8/small_involutions.py`**: Contains the 18 image lists for the pairs with p<=41 and checks that each is a fixed-point-free involution destroying all 1,264,212 ordered nonconstant progressions, 32,404 of them with repeated endpoints.

- Run: `python3 F8/small_involutions.py`

### F9: Elementary ternary groups

**`F9/rank_seven.py`**: Gives the admissible set B of size 139 in H_7, builds the matchings in the subgroup and the partner dictionaries, and checks all admissibility conditions of the result listed for it in VERIFY.md (284672 ordered partner incidences).

- Run: `python3 F9/rank_seven.py`

**`F9/nonsplitting_ranks.py`**: Checks with exact binary lengths that the nonsplitting ranks up to 52 are exactly 1, 2, 7, 12.

- Run: `python3 F9/nonsplitting_ranks.py`

### F10: The prime intervals

**`F10/second_differences.py`**: Checks exhaustively that the list F has no zero second difference modulo seven for nonzero steps modulo sixteen, as needed for the short test.

- Run: `python3 F10/second_differences.py`

**`F10/run.sh`**: Runs the census, compiles and runs the arithmetic filters on all ranks, and passes the remaining 209 and 107 pairs to the two direct matching programs, checking that every one succeeds.

- Run: `cd F10 && sh run.sh`

**`F10/census10.py`**: Enumerates by rank the pairs (d,p) in R, removes the S, T and short-test intervals, and checks that ranks 13 and 14 are empty and all remaining primes are below ten million; gives the assigned column of the table in the result listed for it in VERIFY.md.

- Run: `cd F10 && python3 census10.py`

**`F10/core10.c`**: Applies the scaled test with the CRT permutation of the paper and the reciprocal tests of the result listed for it in VERIFY.md to the census, and prints the pairs passed on to direct matching; gives the reciprocal input and direct columns of the result listed for it in VERIFY.md.

- Run: `gcc -std=c99 -O3 -Wall -o /tmp/core10 F10/core10.c && /tmp/core10 4838400`

**`F10/match10.c`**: Searches for and independently verifies perfect matchings satisfying the result listed for it in VERIFY.md for the direct pairs in ranks two through five (209 pairs).

- Run: `run by F10/run.sh (reads the file low written earlier in the script)`

**`F10/small10.c`**: Searches for and independently verifies symmetric offset matchings satisfying the result listed for it in VERIFY.md for the direct pairs in ranks six through ten (107 pairs).

- Run: `run by F10/run.sh (reads the file high written earlier in the script)`

### G1: Interpolation and large orders

**`G1/interpolation.py`**: Checks the small label tables, constructs and checks the field slopes for the interpolation transfers, verifies the prime gaps 19q'+79<=20q up to 60000, and enumerates the 155 and 30 remaining orders.

- Run: `python3 G1/interpolation.py`

### G2: Joins and the first seventy-three orders

**`G2/certificates.py`**: Checks all small tables, the affine transfers, the outer-MNQ and midpoint shared-point witnesses, and counts the 44, 14 and 15 disjoint positive decisions among the orders in U, leaving 82 unresolved.

- Run: `python3 G2/certificates.py`
- Expected output:

  ```
  44 14 15 73 82
  ```

### G3: Multipliers and shared points

**`G3/shared_points.py`**: Gives the tables and vectors for the shared-point MNQs of orders 154 and 646, checks the hypotheses of the paper and verifies the whole glued tables.

- Run: `python3 G3/shared_points.py`

**`G3/register.py`**: Computes the arithmetic of the register in the window [9,1934]: the members of B and D, the closure under the affine banks and the product rule, and the remaining complements.

- Run: `python3 G3/register.py`

### G4: Thirty-two more orders

**`G4/thirty_two_orders.py`**: Checks the seed tables, the hosts of the result listed for it in VERIFY.md, the joins and the affine transfers of the paper, giving 25, 3 and 4 positive orders (32 in all) and 50 unresolved.

- Run: `python3 G4/thirty_two_orders.py`

### G5: Four blocks with a short block

**`G5/short_block.py`**: Gives the parameters for orders 70, 98 and 242, builds the four-block operation of the result listed for it in VERIFY.md, and checks the Latin property, idempotence and the associativity predicate on every ordered triple.

- Run: `python3 G5/short_block.py`
- Expected output:

  ```
  70 343000 70
  98 941192 98
  242 14172488 242
  ```

### G6: Disjoint transversals

**`G6/transversals.py`**: Supplies the parameters for the 36 orders, checks the hypotheses of the result listed for it in VERIFY.md, builds each table twice by independent methods, checks every ordered triple, and writes the tables to tables.bin.

- Run: `python3 G6/transversals.py`

**`G6/check_tables.c`**: Reads the 36 encoded tables and independently checks idempotence, the Latin property and that associativity holds exactly on the diagonal, counting tables, triples and diagonal hits.

- Run: `python3 G6/transversals.py && gcc -O3 -o /tmp/check_tables G6/check_tables.c && /tmp/check_tables < tables.bin`

### G7: Six small orders and automorphisms

**`G7/joint_verifier.py`**: Reconstructs the tables of the result listed for it in VERIFY.md for orders 22, 74, 86, 94, 106, 122 from the encoded records, after a smoke test at order 19, and checks the Latin property and every ordered triple.

- Run: `python3 G7/joint_verifier.py`
- Expected output:

  ```
  19 6859 19
  22 10648 22
  74 405224 74
  86 636056 86
  94 830584 94
  106 1191016 106
  122 1815848 122
  ```

**`G7/automorphisms.c`**: Exhausts the orbit-by-orbit searches for an MNQ of order 10 or 14 with a nonidentity automorphism of prime order, together with the auxiliary fixed-set tests of sizes 2 through 7, and finds no completion.

- Run: `gcc -O3 -o /tmp/automorphisms G7/automorphisms.c && /tmp/automorphisms`
- Expected output:

  ```
  2 1 1
  3 1 5
  4 1 13
  5 1 259
  6 1 9290
  7 1 2553343
  10 5 5193
  14 7 16339074
  10 3 19169663
  ```

### G8: Two balanced orders

**`G8/balanced_orders.py`**: Decodes the orbit data for the MNQs of orders 30 and 50 and checks the Latin, diagonal and maximal nonassociativity conditions on every ordered triple of the full tables.

- Run: `python3 G8/balanced_orders.py`
- Expected output:

  ```
  30 27000 30
  50 125000 50
  ```

### G9: Prolongations and dihedral constructions

**`G9/label_check.py`**: Lists the label patterns with equal final labels in the five-block prolongation, giving the table of cases in the label check.

- Run: `python3 G9/label_check.py`

**`G9/prolongations.py`**: Builds the MNQs of orders 46, 58 and 62 and verifies the Latin, diagonal and maximal nonassociativity conditions on every ordered triple, together with the order-9 base.

- Run: `python3 G9/prolongations.py`
- Expected output:

  ```
  9 729 9
  46 97336 46
  58 195112 58
  62 238328 62
  ```

**`G9/two_layer.c`**: Exhausts every normalized coefficient tuple for two-layer operations with affine output coordinate on {0,1} x F_p, p = 13, 17, 19, and finds no MNQ.

- Run: `gcc -O3 -o /tmp/two_layer G9/two_layer.c && /tmp/two_layer`
- Expected output:

  ```
  26 175692 96381 241726 4980
  34 810000 319565 930670 25488
  38 1503378 737761 2275024 29544
  ```

### H1: Reversal and symmetry tests

**`H1/anti_automorphisms.c`**: Exhausts the five normalized roots for an order-10 MNQ with an anti-automorphism and finds no completion.

- Run: `gcc -O3 -o /tmp/anti_automorphisms H1/anti_automorphisms.c && /tmp/anti_automorphisms`
- Expected output:

  ```
  000123 146684
  010203 148509
  01111111 9206244
  00011111 4326456
  01010111 6559530
  ```

**`H1/punctured_joins.c`**: Runs the mask exhaustion over the hosts Q_16 and Q_20, bounding the sizes of the sets H and S used to exclude signed and affine joins at orders 46 and 58.

- Run: `gcc -O3 -o /tmp/punctured_joins H1/punctured_joins.c && /tmp/punctured_joins`
- Expected output:

  ```
  16 1 4 1001 46834 0 16
  20 1 5 8568 632070 0 20
  20 1 6 18564 12625668 72 11
  16 -1 4 1001 20770 0 16
  20 -1 5 8568 723132 0 20
  20 -1 6 18564 14298912 270 9
  ```

**`H1/label_layouts.py`**: Enumerates all idempotent label tables and permutations A with three and five labels and asserts that each layout has a triple with the properties used to force a collision.

- Run: `python3 H1/label_layouts.py`
- Expected output:

  ```
  3 2
  5 72
  ```

### H2: Tests on partial operations

**`H2/small_subsets.c`**: Searches all normalized partial tables on a k-set with at most one extra symbol, k = 3 to 7, giving the bounds on |S*S| and on the number of outside entries.

- Run: `gcc -O3 -o /tmp/small_subsets H2/small_subsets.c && /tmp/small_subsets`
- Expected output:

  ```
  3 2 20 5 5 : 0 0 4 1
  4 3 90 1 1 : 0 0 0 0 1
  5 5 3752 0 0 : 0 0 0 0 0 0
  6 7 386513 0 0 : 0 0 0 0 0 0 0
  7 11 325644896 158 0 : 0 0 0 0 0 0 51 107
  ```

**`H2/abelian_bases.c`**: Enumerates the translation-invariant bases on Z/9, (Z/3)^2, Z/11, Z/13 and the two-slope field bases on F_25 and F_37, and excludes every one-point prolongation to an MNQ.

- Run: `gcc -O3 -o /tmp/abelian_bases H2/abelian_bases.c && /tmp/abelian_bases`
- Expected output:

  ```
  9 3 249 6 2588 0 54 0
  9 9 225 0 2101 0 0 0
  11 11 3441 0 36990 0 0 0
  13 13 79259 10 988163 0 373 0
  25 5 133 32 3378 0 1352369 96
  37 37 307 22 47370 0 500257659 0
  ```

### H3: Symbol counts in complementary sets

**`H3/half.c`**: Fills the four blocks of an order-10 table with a five-set S of leakage five, with the symmetry reduction, and finds that no branch reaches the fourth block.

- Run: `gcc -std=c11 -O3 -march=native -o /tmp/half H3/half.c && /tmp/half`
- Expected output:

  ```
  1 58824 33480 0 0
  ```

**`H3/direct.c`**: Independently enumerates the same order-10 configurations with canonical forms and direct triple checks, and finds no completion of the third block.

- Run: `gcc -std=c11 -O3 -o /tmp/direct H3/direct.c && /tmp/direct`
- Expected output:

  ```
  58824 491 343 0
  ```

**`H3/run_five_sets.sh`**: Compiles and runs H3/half.c and H3/direct.c, the latter also under the undefined-behaviour sanitizer.

- Run: `cd H3 && sh run_five_sets.sh`
- Expected output:

  ```
  1 58824 33480 0 0
  58824 491 343 0
  ```

**`H3/closed_families.py`**: Maximizes the number of pairs covered by families of proper closed subsets subject to the size inequalities at orders 26, 34 and 38, giving the lower bounds on generating pairs.

- Run: `python3 H3/closed_families.py`
- Expected output:

  ```
  (66,72,108), (120,132,198,186) and (153,157,234,231,210)
  ```

**`H3/packet.c`**: Searches the nonaffine packet matchings of the result listed for it in VERIFY.md by root, for p = 13, 17, 19, and finds no full branch at p = 13.

- Run: `gcc -std=c11 -O3 -DMOD=13 -o /tmp/packet H3/packet.c && /tmp/packet`
- Expected output:

  ```
  12: 6 6 6 99 1090 7816 41538 122072 173028 80468 10245 177 0 0
  ```

**`H3/scan.c`**: Independently searches the order-26 packet matchings in natural order with direct triple scans and finds no full branch.

- Run: `gcc -std=c11 -O3 -o /tmp/scan H3/scan.c && /tmp/scan`
- Expected output:

  ```
  1 1 18 285 3509 28286 162015 456063 587087 233274 24897 321 0 0
  ```

**`H3/run_packet.sh`**: Compiles and runs H3/packet.c for p = 13, 17, 19 and H3/scan.c, and reruns H3/packet.c at p = 13 under the undefined-behaviour sanitizer.

- Run: `cd H3 && sh run_packet.sh`
- Expected output:

  ```
  12: 6 6 6 99 1090 7816 41538 122072 173028 80468 10245 177 0 0
  1 1 18 285 3509 28286 162015 456063 587087 233274 24897 321 0 0
  ```

### H4: The six escaping entries

**`H4/seq.c`**: Exhausts the normalized partial tables with six escaping entries for the codes 5, 7 and 13, with an audit of the incremental triple test, and finds no path to depth 46.

- Run: `gcc -std=c11 -O3 -DAUDIT -o /tmp/audit H4/seq.c && for which in 5 7 13; do /tmp/audit which; done`
- Expected output:

  ```
  test 4067300 2701184
  test 11011473 6733321
  test 12609560 7684870
  ```

**`H4/run.sh`**: Compiles H4/seq.c with the audit enabled and runs it for the codes 5, 7 and 13.

- Run: `cd H4 && sh run.sh`
- Expected output:

  ```
  test 4067300 2701184
  test 11011473 6733321
  test 12609560 7684870
  ```

### For “Permutations destroying arithmetic progressions in finite abelian groups”

- `D4/register.md`: step-by-step description of `D4/register.sage`, its output markers and final line.
- `D5/sources.md`: SHA-256 digests and byte counts of the Elkies--Swaminathan v3 ancillary archive, `Database.txt` and `CheckCode.txt`; line references; a reading of the prime-field search in `CheckCode.txt`; what `D5/audit.py` checks and its expected output; the column legend of `D5/register.txt`. Section 7.6 (, ).
- `D6/notes.md`: how `D6/replacement_register.py` expands and checks the recipes, its output and digest encoding; how `D6/selection.py` searches, and its output.
- `F3/reciprocal-audit.md`: audit notes on the arithmetic of `F3/reciprocal.c` and its raw output.
- `F4/matchings-format.md`: encoding of the 114 matching certificates in `F4/matchings.py` and what the checker tests.
- `F5/oddverify-checks.md`: the search of `F5/oddmatch.c`, the witness encoding and limits of `F5/oddrow.c`, and every test of `F5/oddverify.c`.
- `F7/remaining_types.md`: the 32 odd abelian types (ranks d = 5,...,10) left for a direct witness after subgroup splitting and the cyclic-subgroup test.
- `F10/verification.md`: how `F10/core10.c`, `F10/match10.c` and `F10/small10.c` implement and verify the tests, with the integer-bound justifications.

### For “Cyclotomic orthomorphisms and the spectrum of maximally nonassociative quasigroups”

- `B2/census.md`: the draft's account of the census membership checks, the cumulative table with its sources, and the complement lists of 82, 50 and 14 orders
- `G1/interpolation_notes.md`: how G1/interpolation.py enumerates words and chooses abscissae, the encoding of F_121, the eventual-existence remark, and the remainder lists of 155 and 30 orders
- `G2/encoding.md`: the encoding of the tables, transfers, cross and star witnesses in G2/certificates.py, its printed counts, and the list of 82 orders remaining after the paper
- `G3/register.md`: the register lemma with its cumulative table, the five m=19 transfers at 1178, 1334, 1406, 1426, 1922, the 23 intermediate balanced orders and the 17 orders of Corollary 
- `G3/shared_points.md`: the data layout of G3/shared_points.py and the displacement sets at order 154
- `G4/records.md`: the record formats of G4/thirty_two_orders.py, the boundary design that motivated the search, the verifier's treatment of mixed words, and the 50 orders remaining after the paper
- `G5/encoding.md`: storage of elements, per-order data (holes, injections, internal operations), the checks performed and the verbatim output of G5/short_block.py.
- `G6/encoding.md`: record fields, digit and polynomial encodings of the fields, the greedy choice of offsets, projected-word counts, the build/rebuild comparison, the partition test, the totals table and the encoding used by G6/check_tables.c.
- `G7/encoding.md`: the base-36 record format, the reconstruction and smoke tests, and the verbatim output of G7/joint_verifier.py.
- `G7/search_notes.md`: the identification of the order-22 witness with the regular-action construction and the remark on the two actions of the fixed point.
- `G8/encoding.md`: the encodings of outputs30, entries30, tail30, outputs50, entries50 and seed16, the checker description and the verbatim output of G8/balanced_orders.py.
- `G8/search_notes.md`: how the boundary permutations were chosen, tail-search pruning rules, node counts, masks and the Fisher-Yates ordering of entries50.
- `G9/encoding.md`: the encoding used by G9/label_check.py and G9/prolongations.py, the decode inputs, the verifier description and the verbatim output.
- `G9/search_notes.md`: how the order-46 coordinate and the dihedral witnesses at 58 and 62 were searched for, with search limits.
- `G7/restrictions-automorphisms-search.md`: orbit enumeration for automorphisms of order 3, 5, 7 at orders 10 and 14, its pruning tests, output counts and the independent second enumeration
- `G7/restrictions-remaining-orders.md`: bounded and heuristic searches at 22, 58 and the two-layer and repair searches through 62 that found nothing
- `G9/restrictions-two-layer.md`: component merging, indexing, integer widths and output counts of the two-layer exhaustion
- `H1/restrictions-search-notes.md`: masks, pruning comparisons and per-root visit counts for anti-automorphisms, the mask exhaustion and output block for punctured joins, and the label-layout enumeration
- `H2/restrictions-search-notes.md`: pruning comparisons, survivor histograms, cover/visit searches, field encodings and output blocks
- `H3/restrictions-search-notes.md`: the two five-set enumerations with their outputs, the closed-family maximization outputs, and the packet searches with depth counts and partial results at 17 and 19
- `H4/restrictions-search-notes.md`: the case codes, the step-by-step enumeration, output tables, AUDIT comparison and the control table with 94 associative triples
