from itertools import permutations,product
def layouts(size):
    labels=range(size)
    def extend(rows):
        idx=len(rows)
        if idx==size:
            for tail in permutations(labels):
                if all(row!=col for row,col in enumerate(tail)) and len({rows[row][col] for row,col in enumerate(tail)})==size:
                    yield rows,tail
            return
        for row in permutations(labels):
            if row[idx]==idx and all(row[col]!=col for col in range(idx+1,size)) and all(old[col]!=row[col] for old in rows for col in labels):
                yield from extend(rows+[row])
    return extend([])
for size in [3,5]:
    total=0
    for rows,tail in layouts(size):
        total+=1
        hits=0
        for first,mid,last in product(range(size),repeat=3):
            if first==mid or mid==last or last==tail[mid]:continue
            left,right=rows[first][mid],rows[mid][last]
            if size==3:
                if mid==tail[first] and right!=first and right!=tail[first] and rows[tail.index(last)][last]==rows[first][right]:hits+=1
            elif mid!=tail[first] and last==tail[left] and right==tail[first]:hits+=1
        assert hits==size
    print(size,total)
