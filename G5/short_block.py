def quadratic(size, left, right):
    squares = {num*num % size for num in range(size)}
    return lambda row, col: (row+(col-row)*(
        left if (col-row) % size in squares else right)) % size

def inner16(row, col):
    cycles = [[8,1,12,15,5,10], [9,14,13,7,11,3,4,6,2]]
    perm = {0:0}
    for part in cycles:
        perm.update(zip(part,part[1:]+part[:1]))
    def combine(first,second,sign):
        return (first+sign*second)%8 + 8*((first//8+second//8)%2)
    return combine(row,perm[combine(col,row,-1)],1)

def inner18(unit,offset):
    rows = [[0,2,4,9,3,14,1,10,16,15,17,12,5,8,13,7,6,11],
            [13,7,12,8,15,3,11,14,2,9,6,16,0,17,5,4,1,10]]
    labels = [(2*unit*(val%9)+offset*(val//9))%18 for val in range(18)]
    assert sorted(labels) == list(range(18))
    def move(val,amount):
        return 9*(val//9)+(val+amount)%9
    def op(row,col):
        layer,shift = divmod(labels.index(row),9)
        index = move(labels.index(col),-shift)
        return labels[move(rows[layer][index],shift)]
    return op

def parameters(order):
    if order == 70:
        maps = [[1,17,4,14,16,8,7,10,6,11,15,2,13,5,9,3],
                [17,14,8,4,6,11,7,13,3,16,2,10,1,9,15,5],
                [10,3,2,14,16,9,15,4,17,6,11,13,8,1,7,5]]
        shifts = [val for val in range(18) if val not in (0,6)]
        seeds = [inner18(7,9),inner18(4,9),inner18(7,13),inner16]
        return 18,16,[1,13,11],[0,15,6],maps,[shifts]*3,{0:0,12:6},seeds
    if order == 98:
        patterns = [(0,17,8),(1,15,6),(2,0,17),(3,4,9),(7,12,3),
                    (10,24,5),(12,13,18),(13,14,19),(15,25,1),(18,8,26),
                    (19,2,14),(20,7,12),(21,22,0),(22,6,25),(23,21,2),
                    (25,26,4),(26,1,20)]
        maps = list(zip(*patterns))
        shifts = [[negative(val) for val in line] for line in maps]
        vals = [0,3,26,9,12,15,23,6,10,4,2,1,13,16,19,22,25,8,14,24,5,18,11,17,7,20,21]
        def inner27(row,col):
            return plus(row,vals[plus(col,negative(row))])
        seeds = [inner27]*3+[quadratic(17,4,8)]
        return 27,17,[26,23,7],[0,11,14],maps,shifts,{},seeds
    assert order == 242
    maps = [
        [47,40,54,10,6,39,44,42,18,57,53,48,4,25,28,52,20,43,31,33,
         22,24,26,41,16,60,23,27,37,46,36,49,17,12,56,14,8,35,15,5,
         38,58,50,11,29,59,2,9,34,21,32,51,55,13,19,3,7,30,45],
        [60,27,46,25,18,44,3,12,31,15,10,34,58,14,56,19,40,28,53,45,
         39,7,57,17,55,50,9,49,16,41,59,2,23,52,6,38,32,47,20,48,
         24,37,5,35,4,8,51,30,36,42,33,29,43,21,54,22,13,26,11],
        [58,8,15,59,49,2,28,4,19,16,11,37,60,34,47,33,30,41,23,36,
         27,54,20,7,25,29,22,9,14,45,21,6,40,13,46,53,48,12,10,32,
         24,42,17,31,50,38,3,51,39,55,18,43,44,5,52,57,26,56,35]]
    shifts = [(31*val)%61 for val in range(2,61)]
    seeds = [quadratic(61,26,10),quadratic(61,31,33),
             quadratic(61,36,45),quadratic(59,4,21)]
    return 61,59,[6,54,14],[0,3,3],maps,[shifts]*3,{0:0,1:31},seeds

def plus(*args):
    return sum(scale*(sum(val//scale for val in args)%3) for scale in (1,3,9))

def negative(val):
    return plus(val,val)

def construct(order):
    size,tail,bias,extra,maps,shifts,holes,seeds = parameters(order)
    assert 3*size+tail == order
    def add(*args):
        return plus(*args) if size == 27 else sum(args)%size
    def neg(val):
        return negative(val) if size == 27 else (-val)%size
    def op(first,last):
        row,initial = divmod(first,size)
        col,final = divmod(last,size)
        if row == col:
            return size*row+seeds[row](initial,final)
        if row == 3:
            return size*((col+1)%3)+add(final,neg(shifts[col-1][initial]),bias[col-1])
        if col == 3:
            return size*((row-1)%3)+add(initial,shifts[row][final],bias[row])
        if col == (row-1)%3:
            return size*((row+1)%3)+add(neg(initial),neg(final),extra[row])
        delta = add(final,neg(initial))
        if delta in maps[row]:
            return 3*size+maps[row].index(delta)
        change = neg(delta) if size == 27 else holes[delta]
        return size*((row-1)%3)+add(initial,change,bias[row])
    return [[op(row,col) for col in range(order)] for row in range(order)]

def check(order):
    table = construct(order)
    domain = list(range(order))
    for row in domain:
        assert table[row][row] == row
        assert all(0 <= val < order for val in table[row])
        assert sorted(table[row]) == domain
        assert sorted(line[row] for line in table) == domain
    total = hits = 0
    for first in domain:
        for mid in domain:
            left = table[table[first][mid]]
            for last in domain:
                same = left[last] == table[first][table[mid][last]]
                assert same == (first == mid == last)
                total += 1
                hits += same
    print(order,total,hits)

for order in (70,98,242):
    check(order)
