from itertools import product

def build(size, multiply, outputs, entries, tail):
    order = size + len(tail)
    assert len(outputs) == size and len(entries) == len(tail)
    assert sorted(hole for hole, left, right in entries) == [
        idx for idx, value in enumerate(outputs) if value == -1]
    table = [[-1] * order for idx in range(order)]
    for row in range(size):
        for arg, value in enumerate(outputs):
            if value >= 0:
                table[row][multiply(row, arg)] = multiply(row, value)
        for extra, (hole, left, right) in enumerate(entries, size):
            table[row][multiply(row, hole)] = extra
            table[row][extra] = multiply(row, right)
            table[extra][row] = multiply(row, left)
    for row, line in enumerate(tail, size):
        for col, value in enumerate(line, size):
            table[row][col] = size + value
    return table

def check(table, order):
    domain = list(range(order))
    assert len(table) == order and all(len(line) == order for line in table)
    assert all(0 <= value < order for line in table for value in line)
    assert all(table[idx][idx] == idx for idx in domain)
    assert all(sorted(line) == domain for line in table)
    assert all(sorted(line) == domain for line in zip(*table))
    total = hits = 0
    for first, middle, last in product(domain, repeat=3):
        lhs = table[table[first][middle]][last]
        rhs = table[first][table[middle][last]]
        assert (lhs == rhs) == (first == middle == last)
        hits += (lhs == rhs)
        total += 1
    assert total == order**3 and hits == order
    print(order, total, hits)

def group21(first, last):
    return (first%7 + 2**(first//7)*(last%7))%7 + 7*((first//7 + last//7)%3)

outputs30 = [0,-1,16,-1,-1,13,1,18,10,12,9,-1,19,-1,-1,-1,-1,-1,20,15,11]
entries30 = [(1,10,3),(3,12,2),(4,20,5),(11,15,4),(13,13,7),
             (14,16,8),(15,19,17),(16,18,14),(17,11,6)]
tail30 = [list(map(int, line)) for line in (
    '083612547', '615084732', '162703485', '426357801', '537248016',
    '804175263', '748531620', '251860374', '370426158')]
check(build(21, group21, outputs30, entries30, tail30), 30)

def group34(first, last):
    return (first%17 + (-1)**(first//17)*(last%17))%17 + 17*((first//17 + last//17)%2)

outputs50 = [0,18] + [-1]*15 + [25,-1,17,19,27,29,20,28,21,31,22,30,23,33,32,24,26]
entries50 = [(2,18,4),(11,19,8),(14,20,14),(5,23,10),
             (4,21,16),(8,25,15),(10,22,9),(16,24,1),
             (12,27,13),(7,26,12),(3,28,6),(9,30,11),
             (13,29,5),(6,32,3),(15,33,2),(18,31,7)]

def combine(first, last, sign):
    return (first + sign*last)%8 + 8*((first//8 + sign*(last//8))%2)

seed16 = [0,12,9,4,6,10,2,11,1,14,8,3,15,7,13,5]
tail50 = [[combine(row, seed16[combine(col, row, -1)], 1)
           for col in range(16)] for row in range(16)]
check(build(34, group34, outputs50, entries50, tail50), 50)
