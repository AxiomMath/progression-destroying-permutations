set -eu
python3 census10.py
for name in core10 match10 small10; do
    gcc -std=c99 -O3 -Wall "$name.c" -o "$name"
done
./core10 4838400 >part2
./core10 10000000 3 4 >part34
./core10 10000000 5 10 >part510
./core10 10000000 11 12 >part1112
cat part2 part34 part510 part1112 >direct
awk '$1<=5' direct >low
awk '$1>=6' direct >high
./match10 <low >checkedlow
./small10 <high >checkedhigh
python3 - <<'PY'
for group,expected in [('low',209),('high',107)]:
    inputs=[tuple(map(int,line.split())) for line in open(group)]
    outputs=[tuple(map(int,line.split())) for line in open('checked'+group)]
    assert len(inputs)==expected and inputs==[(rank,prime) for rank,prime,ok in outputs]
    assert all(ok>0 for rank,prime,ok in outputs)
    print(len(inputs))
PY
