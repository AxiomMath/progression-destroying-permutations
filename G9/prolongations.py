from itertools import product

def decode(half, outputs, holes, bvals, cvals, seed):
    size = 2*half
    length = len(seed)
    order = size + length
    def multiply(row, col):
        return (row + (-1)**(row//half)*col)%half + half*((row//half + col//half)%2)
    def combine(row, col, sign):
        width = length//2
        return (row + sign*col)%width + width*((row//width + col//width)%2)
    assert len(outputs) == size and all(-1 <= value < size for value in outputs)
    assert len(holes) == len(bvals) == len(cvals) == length
    assert sorted(holes) == [idx for idx in range(size) if outputs[idx] == -1]
    assert all(0 <= value < size for value in bvals+cvals)
    assert sorted(seed) == list(range(length))
    table = [[-1]*order for row in range(order)]
    for row in range(size):
        for arg, value in enumerate(outputs):
            if value != -1:
                table[row][multiply(row,arg)] = multiply(row,value)
        for idx in range(length):
            table[row][multiply(row,holes[idx])] = size+idx
            table[row][size+idx] = multiply(row,bvals[idx])
            table[size+idx][row] = multiply(row,cvals[idx])
    for row,col in product(range(length), repeat=2):
        table[size+row][size+col] = size + combine(row,seed[combine(col,row,-1)],1)
    return table

def verify(table, order):
    points = list(range(order))
    assert len(table) == order and all(len(row) == order for row in table)
    assert all(0 <= value < order for row in table for value in row)
    assert all(table[idx][idx] == idx for idx in points)
    assert all(sorted(row) == points for row in table)
    assert all(sorted(col) == points for col in zip(*table))
    total = hits = 0
    for first, middle, last in product(points, repeat=3):
        lhs = table[table[first][middle]][last]
        rhs = table[first][table[middle][last]]
        assert (lhs == rhs) == (first == middle == last)
        total += 1
        hits += lhs == rhs
    assert total == order**3 and hits == order
    print(order, total, hits)

def small(first, last):
    seed = [0,3,6,2,7,4,1,8,5]
    def add(*values):
        return sum(value%3 for value in values)%3 + 3*(sum(value//3 for value in values)%3)
    def minus(value):
        return add(value,value)
    if first == last == 45:
        return 45
    row, xx = divmod(first,9)
    col, yy = divmod(last,9)
    if last == 45:
        return 9*((row+3)%5) + add(xx,xx,3)
    if first == 45:
        return 9*((col+2)%5) + add(yy,yy,6)
    diff = (col-row)%5
    if diff == 0:
        return 9*row + add(xx,seed[add(yy,minus(xx))])
    if diff == 1 and yy == add(xx,3):
        return 45
    value = add(xx,yy)
    if diff == 4:
        value = (value+1)%3 + 3*((- (value//3))%3)
    return 9*((row+3*diff)%5) + value

interior = [[small(row,col) for col in range(9)] for row in range(9)]
verify(interior, 9)
for row,col in product(range(9),repeat=2):
    forbidden = (-row-col)%3 + 3*((-(row//3)-(col//3))%3)
    if row != col:
        assert interior[row][col] != forbidden
verify([[small(row,col) for col in range(46)] for row in range(46)], 46)

verify(decode(21,
    [0,-1,-1,-1,-1,28,-1,-1,-1,-1,34,-1,37,-1,20,18,17,19,39,41,-1,
     31,-1,29,32,21,33,22,30,-1,23,35,24,36,25,40,26,38,-1,27,-1,-1],
    [1,2,3,4,6,7,8,9,11,13,20,22,29,38,40,41],
    [9,12,13,8,15,4,10,1,16,11,3,14,6,2,7,5],
    [28,32,29,35,41,27,38,30,33,40,31,26,37,34,39,36],
    [0,12,9,4,6,10,2,11,1,14,8,3,15,7,13,5]), 58)

verify(decode(21,
    [0]+[-1]*19+[41,31,21,32,22,33,23,34,24,35,25,36,26,37,27,38,28,39,29,40,30,-1],
    [7,8,13,17,14,6,9,12,5,3,19,18,41,15,11,2,1,10,16,4],
    [6,10,18,3,14,5,7,4,8,13,2,1,11,12,16,17,9,19,20,15],
    [23,25,35,36,34,31,22,29,26,39,37,30,24,40,32,27,41,33,38,28],
    [0,11,14,5,10,18,15,8,7,2,4,16,19,17,12,3,1,13,9,6]), 62)
