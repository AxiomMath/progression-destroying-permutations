set -e
ulimit -v 1048576
gcc -std=c11 -O3 -Wall -Wextra -march=native -DAUDIT seq.c -o audit
for which in 5 7 13; do timeout 300 ./audit "$which"; done
