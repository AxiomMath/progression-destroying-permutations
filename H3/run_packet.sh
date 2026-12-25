ulimit -v 1048576
for prime in 13 17 19; do
  gcc -std=c11 -O3 -march=native -DMOD=$prime packet.c -o packet-$prime
  timeout 300 ./packet-$prime
done
gcc -std=c11 -O3 scan.c -o scan && timeout 120 ./scan
gcc -std=c11 -O2 -fsanitize=undefined -fno-sanitize-recover -DMOD=13 packet.c -o checked && timeout 60 ./checked
