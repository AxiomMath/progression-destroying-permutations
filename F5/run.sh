gcc -O3 oddmatch.c -o oddmatch
./oddmatch
gcc -O3 oddrow.c -o oddrow
gcc -O3 oddverify.c -o oddverify
./oddrow 271 3000000 >oddfull
./oddverify <oddfull
