#!/usr/bin/env bash
# Runs every program cited by: Cyclotomic orthomorphisms and the spectrum of maximally nonassociative quasigroups
set -u
cd "$(dirname "$0")"
fail=0
echo '== G1/interpolation.py'
out=$( ( python3 G1/interpolation.py ) 2>&1 ) || { echo 'FAILED: G1/interpolation.py'; fail=1; }
echo '== G3/register.py'
out=$( ( python3 G3/register.py ) 2>&1 ) || { echo 'FAILED: G3/register.py'; fail=1; }
echo '== B2/order18.py'
out=$( ( python3 B2/order18.py ) 2>&1 ) || { echo 'FAILED: B2/order18.py'; fail=1; }
echo '== G5/short_block.py'
out=$( ( python3 G5/short_block.py ) 2>&1 ) || { echo 'FAILED: G5/short_block.py'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '242 14172488 242' || { echo 'OUTPUT MISMATCH: G5/short_block.py'; fail=1; }
echo '== G7/joint_verifier.py'
out=$( ( python3 G7/joint_verifier.py ) 2>&1 ) || { echo 'FAILED: G7/joint_verifier.py'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '122 1815848 122' || { echo 'OUTPUT MISMATCH: G7/joint_verifier.py'; fail=1; }
echo '== G6/transversals.py'
out=$( ( python3 G6/transversals.py ) 2>&1 ) || { echo 'FAILED: G6/transversals.py'; fail=1; }
echo '== G6/check_tables.c'
out=$( ( python3 G6/transversals.py && gcc -O3 -o /tmp/check_tables G6/check_tables.c && /tmp/check_tables < tables.bin ) 2>&1 ) || { echo 'FAILED: G6/check_tables.c'; fail=1; }
echo '== G8/balanced_orders.py'
out=$( ( python3 G8/balanced_orders.py ) 2>&1 ) || { echo 'FAILED: G8/balanced_orders.py'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '50 125000 50' || { echo 'OUTPUT MISMATCH: G8/balanced_orders.py'; fail=1; }
echo '== G9/prolongations.py'
out=$( ( python3 G9/prolongations.py ) 2>&1 ) || { echo 'FAILED: G9/prolongations.py'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '62 238328 62' || { echo 'OUTPUT MISMATCH: G9/prolongations.py'; fail=1; }
echo '== G9/label_check.py'
out=$( ( python3 G9/label_check.py ) 2>&1 ) || { echo 'FAILED: G9/label_check.py'; fail=1; }
echo '== G2/certificates.py'
out=$( ( python3 G2/certificates.py ) 2>&1 ) || { echo 'FAILED: G2/certificates.py'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '44 14 15 73 82' || { echo 'OUTPUT MISMATCH: G2/certificates.py'; fail=1; }
echo '== G3/shared_points.py'
out=$( ( python3 G3/shared_points.py ) 2>&1 ) || { echo 'FAILED: G3/shared_points.py'; fail=1; }
echo '== G4/thirty_two_orders.py'
out=$( ( python3 G4/thirty_two_orders.py ) 2>&1 ) || { echo 'FAILED: G4/thirty_two_orders.py'; fail=1; }
echo '== G7/automorphisms.c'
out=$( ( gcc -O3 -o /tmp/automorphisms G7/automorphisms.c && /tmp/automorphisms ) 2>&1 ) || { echo 'FAILED: G7/automorphisms.c'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '10 3 19169663' || { echo 'OUTPUT MISMATCH: G7/automorphisms.c'; fail=1; }
echo '== H3/closed_families.py'
out=$( ( python3 H3/closed_families.py ) 2>&1 ) || { echo 'FAILED: H3/closed_families.py'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '38 5 210' || { echo 'OUTPUT MISMATCH: H3/closed_families.py'; fail=1; }
echo '== H2/small_subsets.c'
out=$( ( gcc -O3 -o /tmp/small_subsets H2/small_subsets.c && /tmp/small_subsets ) 2>&1 ) || { echo 'FAILED: H2/small_subsets.c'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '7 11 325644896 158 0 : 0 0 0 0 0 0 51 107' || { echo 'OUTPUT MISMATCH: H2/small_subsets.c'; fail=1; }
echo '== G9/two_layer.c'
out=$( ( gcc -O3 -o /tmp/two_layer G9/two_layer.c && /tmp/two_layer ) 2>&1 ) || { echo 'FAILED: G9/two_layer.c'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '38 1503378 737761 2275024 29544' || { echo 'OUTPUT MISMATCH: G9/two_layer.c'; fail=1; }
echo '== H1/punctured_joins.c'
out=$( ( gcc -O3 -o /tmp/punctured_joins H1/punctured_joins.c && /tmp/punctured_joins ) 2>&1 ) || { echo 'FAILED: H1/punctured_joins.c'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '20 -1 6 18564 14298912 270 9' || { echo 'OUTPUT MISMATCH: H1/punctured_joins.c'; fail=1; }
echo '== H1/label_layouts.py'
out=$( ( python3 H1/label_layouts.py ) 2>&1 ) || { echo 'FAILED: H1/label_layouts.py'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '5 72' || { echo 'OUTPUT MISMATCH: H1/label_layouts.py'; fail=1; }
echo '== H2/abelian_bases.c'
out=$( ( gcc -O3 -o /tmp/abelian_bases H2/abelian_bases.c && /tmp/abelian_bases ) 2>&1 ) || { echo 'FAILED: H2/abelian_bases.c'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '37 37 307 22 47370 0 500257659 0' || { echo 'OUTPUT MISMATCH: H2/abelian_bases.c'; fail=1; }
echo '== H1/anti_automorphisms.c'
out=$( ( gcc -O3 -o /tmp/anti_automorphisms H1/anti_automorphisms.c && /tmp/anti_automorphisms ) 2>&1 ) || { echo 'FAILED: H1/anti_automorphisms.c'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '01010111 6559530' || { echo 'OUTPUT MISMATCH: H1/anti_automorphisms.c'; fail=1; }
echo '== H3/packet.c'
out=$( ( gcc -std=c11 -O3 -DMOD=13 -o /tmp/packet H3/packet.c && /tmp/packet ) 2>&1 ) || { echo 'FAILED: H3/packet.c'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '12: 6 6 6 99 1090 7816 41538 122072 173028 80468 10245 177 0 0' || { echo 'OUTPUT MISMATCH: H3/packet.c'; fail=1; }
echo '== H3/scan.c'
out=$( ( gcc -std=c11 -O3 -o /tmp/scan H3/scan.c && /tmp/scan ) 2>&1 ) || { echo 'FAILED: H3/scan.c'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '1 1 18 285 3509 28286 162015 456063 587087 233274 24897 321 0 0' || { echo 'OUTPUT MISMATCH: H3/scan.c'; fail=1; }
echo '== H3/run_packet.sh'
out=$( ( cd H3 && sh run_packet.sh ) 2>&1 ) || { echo 'FAILED: H3/run_packet.sh'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '1 1 18 285 3509 28286 162015 456063 587087 233274 24897 321 0 0' || { echo 'OUTPUT MISMATCH: H3/run_packet.sh'; fail=1; }
echo '== H3/half.c'
out=$( ( gcc -std=c11 -O3 -march=native -o /tmp/half H3/half.c && /tmp/half ) 2>&1 ) || { echo 'FAILED: H3/half.c'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '1 58824 33480 0 0' || { echo 'OUTPUT MISMATCH: H3/half.c'; fail=1; }
echo '== H3/direct.c'
out=$( ( gcc -std=c11 -O3 -o /tmp/direct H3/direct.c && /tmp/direct ) 2>&1 ) || { echo 'FAILED: H3/direct.c'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '58824 491 343 0' || { echo 'OUTPUT MISMATCH: H3/direct.c'; fail=1; }
echo '== H3/run_five_sets.sh'
out=$( ( cd H3 && sh run_five_sets.sh ) 2>&1 ) || { echo 'FAILED: H3/run_five_sets.sh'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '58824 491 343 0' || { echo 'OUTPUT MISMATCH: H3/run_five_sets.sh'; fail=1; }
echo '== H4/seq.c'
out=$( ( gcc -std=c11 -O3 -DAUDIT -o /tmp/audit H4/seq.c && for which in 5 7 13; do /tmp/audit $which; done ) 2>&1 ) || { echo 'FAILED: H4/seq.c'; fail=1; }
printf '%s\n' "$out" | grep -qF -- 'test 12609560 7684870' || { echo 'OUTPUT MISMATCH: H4/seq.c'; fail=1; }
echo '== H4/run.sh'
out=$( ( cd H4 && sh run.sh ) 2>&1 ) || { echo 'FAILED: H4/run.sh'; fail=1; }
printf '%s\n' "$out" | grep -qF -- 'test 12609560 7684870' || { echo 'OUTPUT MISMATCH: H4/run.sh'; fail=1; }
[ $fail -eq 0 ] && echo "ALL CHECKS PASSED (skipped ones listed above)"
exit $fail
