# Verification manifest

Each row is one program a paper cites: the result it supports, as numbered in that paper (with its section), how to run it, what it must print, and how long it took on a 64-core x86-64 Linux machine (Python 3.12, gcc 13). `verify-ap.sh` and `verify-latin.sh` run every program of one paper and compare the outputs the paper quotes.

## Permutations destroying arithmetic progressions in finite abelian groups

| Program | Supports | Run | Expected output | Time |
|---|---|---|---|---|
| `D4/register.sage` | Lemma 7.8, §7.4 | `sage -python D4/register.sage` | `224 [8237, 0, 216]` | not run here (needs Sage) |
| `D4/small_orders.py` | Theorem 7.11, §7.5 | `python3 D4/small_orders.py` | stated in the text | 0s |
| `D5/audit.py` | Lemma 7.12, §7.6 | `run by D5/run.sh (reads the arXiv source archive es.tgz that the script downloads)` | `false [11, 13, 29, 31] pairs 54831621 hist [(0, 44), (1, 60), (2, 54), (3, 47)] / no_repair [17] changed 160` | see its directory's script |
| `D5/run.sh` | Lemma 7.12, §7.6 | `cd D5 && sh run.sh` | stated in the text | under a minute (rebuilds the register; its SHA-256 matches the paper) |
| `D6/replacement_register.py` | Theorem 7.13, §7.7; §7.7 | `python3 D6/replacement_register.py` | `209 11 1303 109665250 498292 / ad3f8bb68f466f3c47701a2915cb7cb1d57d06be070dd226396c6694f8f090ee` | 18s |
| `D6/selection.py` | Lemma 7.15, §7.7 | `cat D6/replacement_register.py D6/selection.py \| python3 -` | `209 11 1303 109665250 498292 / ad3f8bb68f466f3c47701a2915cb7cb1d57d06be070dd226396c6694f8f090ee / fallback 11 [] / fallb…` | 18s |
| `F1/arc_tables.py` | Lemma 10.7, §10.1 | `python3 F1/arc_tables.py` | stated in the text | 0s |
| `F1/square_certificates.py` | Lemma 10.10, §10.1 | `python3 F1/square_certificates.py` | stated in the text | 0s |
| `F3/wrap_filter.py` | Lemma 10.18, §10.3 | `python3 F3/wrap_filter.py` | `216 37` | 1s |
| `F3/direct_witnesses.py` | Lemma 10.21, §10.3 | `python3 F3/direct_witnesses.py` | stated in the text | 0s |
| `F3/reciprocal.c` | Lemma 10.21, §10.3 | `gcc -O3 -o /tmp/reciprocal F3/reciprocal.c && /tmp/reciprocal` | `4 2827 2844 / 8 2822 2839 / 16 2806 2819 / 32 2747 2760 / 64 2554 2561 / 128 3705 3710 / 256 5456 5459 / 512 4925 4919 /…` | 145s |
| `F4/matchings.py` | Lemma 11.3, §11.1 | `python3 F4/matchings.py` | `114 2870798` | 3s |
| `F4/sigma_survivors.py` | Theorem 11.9, §11.4 | `python3 F4/sigma_survivors.py` | stated in the text | 0s |
| `F4/small_primes.py` | Theorem 11.10, §11.5 | `python3 F4/small_primes.py` | stated in the text | 0s |
| `F5/oddmatch.c` | Lemma 11.18, §11.9 | `gcc -O3 -o /tmp/oddmatch F5/oddmatch.c && /tmp/oddmatch` | stated in the text | 2s |
| `F5/oddrow.c` | Lemma 11.19, §11.9 | `gcc -O3 -o /tmp/oddrow F5/oddrow.c && /tmp/oddrow 271 3000000 > /tmp/oddfull` | stated in the text | 28s |
| `F5/oddverify.c` | Lemma 11.19, §11.9 | `run by F5/run.sh after F5/oddrow.c (reads its output)` | stated in the text | see its directory's script |
| `F5/run.sh` | Lemma 11.19, §11.9 | `cd F5 && sh run.sh` | stated in the text | 94s |
| `F7/port_witnesses.cpp` | Lemma 12.10, §12.2 | `g++ -std=c++20 -O3 -o /tmp/port_witnesses F7/port_witnesses.cpp && /tmp/port_witnesses` | stated in the text | 55s |
| `F9/rank_seven.py` | Lemma 12.16, §12.3 | `python3 F9/rank_seven.py` | stated in the text | 1s |
| `F9/nonsplitting_ranks.py` | Lemma 12.17, §12.3 | `python3 F9/nonsplitting_ranks.py` | stated in the text | 0s |
| `F8/two_labels.py` | Lemma 12.20, §12.4 | `python3 F8/two_labels.py` | stated in the text | 0s |
| `F8/least_spans.c` | Lemma 12.21, §12.4 | `gcc -O3 -o /tmp/least_spans F8/least_spans.c && /tmp/least_spans` | stated in the text | 3s |
| `F8/tiles.py` | Lemma 12.25, §12.4 | `python3 F8/tiles.py` | stated in the text | 0s |
| `F8/fit_inequality.py` | Corollary 12.26, §12.4 | `python3 F8/fit_inequality.py` | stated in the text | 0s |
| `F8/small_involutions.py` | Lemma 12.28, §12.4 | `python3 F8/small_involutions.py` | stated in the text | 1s |
| `F10/second_differences.py` | Lemma 12.32, §12.5 | `python3 F10/second_differences.py` | stated in the text | 0s |
| `F10/core10.c` | Lemma 12.36, §12.5 | `gcc -std=c99 -O3 -Wall -o /tmp/core10 F10/core10.c && /tmp/core10 4838400` | stated in the text | 40s |
| `F10/run.sh` | Lemma 12.36, §12.5 | `cd F10 && sh run.sh` | stated in the text | 563s |
| `F10/census10.py` | Lemma 12.36, §12.5 | `cd F10 && python3 census10.py` | stated in the text | 1s |
| `F10/match10.c` | Lemma 12.36, §12.5 | `run by F10/run.sh (reads the file low written earlier in the script)` | stated in the text | see its directory's script |
| `F10/small10.c` | Lemma 12.36, §12.5 | `run by F10/run.sh (reads the file high written earlier in the script)` | stated in the text | see its directory's script |

Descriptions and data the paper cites: `D4/register.md`, `D5/sources.md`, `D5/register.txt`, `D6/notes.md`, `F3/reciprocal-audit.md`, `F5/oddverify-checks.md`, `F7/remaining_types.md`, `F10/verification.md`.

## Cyclotomic orthomorphisms and the spectrum of maximally nonassociative quasigroups

| Program | Supports | Run | Expected output | Time |
|---|---|---|---|---|
| `G1/interpolation.py` | Lemma 3.6, §3.2; Theorem 3.7, §3.2 | `python3 G1/interpolation.py` | stated in the text | 8s |
| `G3/register.py` | §3.2; §5 | `python3 G3/register.py` | stated in the text | 0s |
| `B2/order18.py` | Lemma 3.14, §3.6 | `python3 B2/order18.py` | stated in the text | 0s |
| `G5/short_block.py` | Lemma 4.2, §4.1 | `python3 G5/short_block.py` | `70 343000 70 / 98 941192 98 / 242 14172488 242` | 1s |
| `G7/joint_verifier.py` | Lemma 4.3, §4.1; Lemma 4.8, §4.3 | `python3 G7/joint_verifier.py` | `19 6859 19 / 22 10648 22 / 74 405224 74 / 86 636056 86 / 94 830584 94 / 106 1191016 106 / 122 1815848 122` | 1s |
| `G6/transversals.py` | Lemma 4.6, §4.2; §5 | `python3 G6/transversals.py` | stated in the text | 6s |
| `G6/check_tables.c` | Lemma 4.6, §4.2 | `python3 G6/transversals.py && gcc -O3 -o /tmp/check_tables G6/check_tables.c && /tmp/check_tables < tables.bin` | stated in the text | not run here (needs its inputs) |
| `G8/balanced_orders.py` | Lemma 4.9, §4.3; Lemma 4.10, §4.3 | `python3 G8/balanced_orders.py` | `30 27000 30 / 50 125000 50` | 0s |
| `G9/prolongations.py` | Lemma 4.11, §4.3; Lemma 4.13, §4.4 | `python3 G9/prolongations.py` | `9 729 9 / 46 97336 46 / 58 195112 58 / 62 238328 62` | 0s |
| `G9/label_check.py` | Lemma 4.12, §4.4 | `python3 G9/label_check.py` | stated in the text | 0s |
| `G2/certificates.py` | Lemma 5.1, §5 | `python3 G2/certificates.py` | `44 14 15 73 82` | 18s |
| `G3/shared_points.py` | Lemma 5.2, §5 | `python3 G3/shared_points.py` | stated in the text | 14s |
| `G4/thirty_two_orders.py` | Lemma 5.3, §5; Lemma 5.4, §5; §5 | `python3 G4/thirty_two_orders.py` | stated in the text | 1s |
| `G7/automorphisms.c` | Lemma 6.1, §6.1; Lemma 6.3, §6.1 | `gcc -O3 -o /tmp/automorphisms G7/automorphisms.c && /tmp/automorphisms` | `2 1 1 / 3 1 5 / 4 1 13 / 5 1 259 / 6 1 9290 / 7 1 2553343 / 10 5 5193 / 14 7 16339074 / 10 3 19169663` | 7s |
| `H3/closed_families.py` | Lemma 6.4, §6.1 | `python3 H3/closed_families.py` | `38 5 210` | 0s |
| `H2/small_subsets.c` | Lemma 6.6, §6.1 | `gcc -O3 -o /tmp/small_subsets H2/small_subsets.c && /tmp/small_subsets` | `3 2 20 5 5 : 0 0 4 1 / 4 3 90 1 1 : 0 0 0 0 1 / 5 5 3752 0 0 : 0 0 0 0 0 0 / 6 7 386513 0 0 : 0 0 0 0 0 0 0 / 7 11 32564…` | 43s |
| `G9/two_layer.c` | Lemma 6.7, §6.2 | `gcc -O3 -o /tmp/two_layer G9/two_layer.c && /tmp/two_layer` | `26 175692 96381 241726 4980 / 34 810000 319565 930670 25488 / 38 1503378 737761 2275024 29544` | 14s |
| `H1/punctured_joins.c` | §6.2; Lemma 6.10, §6.2 | `gcc -O3 -o /tmp/punctured_joins H1/punctured_joins.c && /tmp/punctured_joins` | `16 1 4 1001 46834 0 16 / 20 1 5 8568 632070 0 20 / 20 1 6 18564 12625668 72 11 / 16 -1 4 1001 20770 0 16 / 20 -1 5 8568 …` | 3s |
| `H1/label_layouts.py` | Lemma 6.11, §6.2 | `python3 H1/label_layouts.py` | `3 2 / 5 72` | 0s |
| `H2/abelian_bases.c` | Lemma 6.14, §6.2 | `gcc -O3 -o /tmp/abelian_bases H2/abelian_bases.c && /tmp/abelian_bases` | `9 3 249 6 2588 0 54 0 / 9 9 225 0 2101 0 0 0 / 11 11 3441 0 36990 0 0 0 / 13 13 79259 10 988163 0 373 0 / 25 5 133 32 33…` | 72s |
| `H1/anti_automorphisms.c` | Lemma 6.17, §6.3 | `gcc -O3 -o /tmp/anti_automorphisms H1/anti_automorphisms.c && /tmp/anti_automorphisms` | `000123 146684 / 010203 148509 / 01111111 9206244 / 00011111 4326456 / 01010111 6559530` | 5s |
| `H3/packet.c` | Lemma 6.19, §6.3 | `gcc -std=c11 -O3 -DMOD=13 -o /tmp/packet H3/packet.c && /tmp/packet` | `12: 6 6 6 99 1090 7816 41538 122072 173028 80468 10245 177 0 0` | 1s |
| `H3/scan.c` | Lemma 6.19, §6.3 | `gcc -std=c11 -O3 -o /tmp/scan H3/scan.c && /tmp/scan` | `1 1 18 285 3509 28286 162015 456063 587087 233274 24897 321 0 0` | 8s |
| `H3/run_packet.sh` | Lemma 6.19, §6.3 | `cd H3 && sh run_packet.sh` | `12: 6 6 6 99 1090 7816 41538 122072 173028 80468 10245 177 0 0 / 1 1 18 285 3509 28286 162015 456063 587087 233274 24897…` | 611s |
| `H3/half.c` | Lemma 6.21, §6.4 | `gcc -std=c11 -O3 -march=native -o /tmp/half H3/half.c && /tmp/half` | `1 58824 33480 0 0` | 44s |
| `H3/direct.c` | Lemma 6.21, §6.4 | `gcc -std=c11 -O3 -o /tmp/direct H3/direct.c && /tmp/direct` | `58824 491 343 0` | 3s |
| `H3/run_five_sets.sh` | Lemma 6.21, §6.4 | `cd H3 && sh run_five_sets.sh` | `1 58824 33480 0 0 / 58824 491 343 0` | 52s |
| `H4/seq.c` | Lemma 6.24, §6.4 | `gcc -std=c11 -O3 -DAUDIT -o /tmp/audit H4/seq.c && for which in 5 7 13; do /tmp/audit $which; done` | `test 4067300 2701184 / test 11011473 6733321 / test 12609560 7684870` | 86s |
| `H4/run.sh` | Lemma 6.24, §6.4 | `cd H4 && sh run.sh` | `test 4067300 2701184 / test 11011473 6733321 / test 12609560 7684870` | 61s |

## Requirements

Python 3.12, gcc and g++ with `-std=c++20`, SageMath (`D4/register.sage`), and network access for `D5/run.sh`. The longest single checks take about ten minutes each (`F10/run.sh`, `H3/run_packet.sh`).
