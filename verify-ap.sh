#!/usr/bin/env bash
# Runs every program cited by: Permutations destroying arithmetic progressions in finite abelian groups
set -u
cd "$(dirname "$0")"
fail=0
echo '== D4/register.sage'
if ! command -v sage >/dev/null 2>&1; then echo 'SKIPPED: D4/register.sage (needs sage)'; else
out=$( ( sage -python D4/register.sage ) 2>&1 ) || { echo 'FAILED: D4/register.sage'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '224 [8237, 0, 216]' || { echo 'OUTPUT MISMATCH: D4/register.sage'; fail=1; }
fi
echo '== D4/small_orders.py'
out=$( ( python3 D4/small_orders.py ) 2>&1 ) || { echo 'FAILED: D4/small_orders.py'; fail=1; }
echo '== D5/run.sh'
out=$( ( cd D5 && sh run.sh ) 2>&1 ) || { echo 'FAILED: D5/run.sh'; fail=1; }
echo '== D6/replacement_register.py'
out=$( ( python3 D6/replacement_register.py ) 2>&1 ) || { echo 'FAILED: D6/replacement_register.py'; fail=1; }
printf '%s\n' "$out" | grep -qF -- 'ad3f8bb68f466f3c47701a2915cb7cb1d57d06be070dd226396c6694f8f090ee' || { echo 'OUTPUT MISMATCH: D6/replacement_register.py'; fail=1; }
echo '== D6/selection.py'
out=$( ( cat D6/replacement_register.py D6/selection.py | python3 - ) 2>&1 ) || { echo 'FAILED: D6/selection.py'; fail=1; }
printf '%s\n' "$out" | grep -qF -- 'matched 209' || { echo 'OUTPUT MISMATCH: D6/selection.py'; fail=1; }
echo '== F1/arc_tables.py'
out=$( ( python3 F1/arc_tables.py ) 2>&1 ) || { echo 'FAILED: F1/arc_tables.py'; fail=1; }
echo '== F1/square_certificates.py'
out=$( ( python3 F1/square_certificates.py ) 2>&1 ) || { echo 'FAILED: F1/square_certificates.py'; fail=1; }
echo '== F3/wrap_filter.py'
out=$( ( python3 F3/wrap_filter.py ) 2>&1 ) || { echo 'FAILED: F3/wrap_filter.py'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '216 37' || { echo 'OUTPUT MISMATCH: F3/wrap_filter.py'; fail=1; }
echo '== F3/direct_witnesses.py'
out=$( ( python3 F3/direct_witnesses.py ) 2>&1 ) || { echo 'FAILED: F3/direct_witnesses.py'; fail=1; }
echo '== F3/reciprocal.c'
out=$( ( gcc -O3 -o /tmp/reciprocal F3/reciprocal.c && /tmp/reciprocal ) 2>&1 ) || { echo 'FAILED: F3/reciprocal.c'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '55753 219' || { echo 'OUTPUT MISMATCH: F3/reciprocal.c'; fail=1; }
echo '== F4/matchings.py'
out=$( ( python3 F4/matchings.py ) 2>&1 ) || { echo 'FAILED: F4/matchings.py'; fail=1; }
printf '%s\n' "$out" | grep -qF -- '114 2870798' || { echo 'OUTPUT MISMATCH: F4/matchings.py'; fail=1; }
echo '== F4/sigma_survivors.py'
out=$( ( python3 F4/sigma_survivors.py ) 2>&1 ) || { echo 'FAILED: F4/sigma_survivors.py'; fail=1; }
echo '== F4/small_primes.py'
out=$( ( python3 F4/small_primes.py ) 2>&1 ) || { echo 'FAILED: F4/small_primes.py'; fail=1; }
echo '== F5/oddmatch.c'
out=$( ( gcc -O3 -o /tmp/oddmatch F5/oddmatch.c && /tmp/oddmatch ) 2>&1 ) || { echo 'FAILED: F5/oddmatch.c'; fail=1; }
echo '== F5/oddrow.c'
out=$( ( gcc -O3 -o /tmp/oddrow F5/oddrow.c && /tmp/oddrow 271 3000000 > /tmp/oddfull ) 2>&1 ) || { echo 'FAILED: F5/oddrow.c'; fail=1; }
echo '== F5/run.sh'
out=$( ( cd F5 && sh run.sh ) 2>&1 ) || { echo 'FAILED: F5/run.sh'; fail=1; }
echo '== F7/port_witnesses.cpp'
out=$( ( g++ -std=c++20 -O3 -o /tmp/port_witnesses F7/port_witnesses.cpp && /tmp/port_witnesses ) 2>&1 ) || { echo 'FAILED: F7/port_witnesses.cpp'; fail=1; }
echo '== F9/rank_seven.py'
out=$( ( python3 F9/rank_seven.py ) 2>&1 ) || { echo 'FAILED: F9/rank_seven.py'; fail=1; }
echo '== F9/nonsplitting_ranks.py'
out=$( ( python3 F9/nonsplitting_ranks.py ) 2>&1 ) || { echo 'FAILED: F9/nonsplitting_ranks.py'; fail=1; }
echo '== F8/two_labels.py'
out=$( ( python3 F8/two_labels.py ) 2>&1 ) || { echo 'FAILED: F8/two_labels.py'; fail=1; }
echo '== F8/least_spans.c'
out=$( ( gcc -O3 -o /tmp/least_spans F8/least_spans.c && /tmp/least_spans ) 2>&1 ) || { echo 'FAILED: F8/least_spans.c'; fail=1; }
echo '== F8/tiles.py'
out=$( ( python3 F8/tiles.py ) 2>&1 ) || { echo 'FAILED: F8/tiles.py'; fail=1; }
echo '== F8/fit_inequality.py'
out=$( ( python3 F8/fit_inequality.py ) 2>&1 ) || { echo 'FAILED: F8/fit_inequality.py'; fail=1; }
echo '== F8/small_involutions.py'
out=$( ( python3 F8/small_involutions.py ) 2>&1 ) || { echo 'FAILED: F8/small_involutions.py'; fail=1; }
echo '== F10/second_differences.py'
out=$( ( python3 F10/second_differences.py ) 2>&1 ) || { echo 'FAILED: F10/second_differences.py'; fail=1; }
echo '== F10/core10.c'
out=$( ( gcc -std=c99 -O3 -Wall -o /tmp/core10 F10/core10.c && /tmp/core10 4838400 ) 2>&1 ) || { echo 'FAILED: F10/core10.c'; fail=1; }
echo '== F10/run.sh'
out=$( ( cd F10 && sh run.sh ) 2>&1 ) || { echo 'FAILED: F10/run.sh'; fail=1; }
echo '== F10/census10.py'
out=$( ( cd F10 && python3 census10.py ) 2>&1 ) || { echo 'FAILED: F10/census10.py'; fail=1; }
[ $fail -eq 0 ] && echo "ALL CHECKS PASSED (skipped ones listed above)"
exit $fail
