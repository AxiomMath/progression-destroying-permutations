ulimit -v 1048576
gcc -std=c11 -O3 -march=native half.c -o half && timeout 180 ./half
gcc -std=c11 -O3 direct.c -o direct && timeout 180 ./direct
gcc -std=c11 -O3 -fsanitize=undefined -fno-sanitize-recover direct.c -o directub && timeout 120 ./directub
