from itertools import combinations
def tile(period,shift,blocks):
    support=set(sum(blocks,[]))
    assert len(support)==sum(map(len,blocks)) and min(support)>=0 and max(support)<period
    for block in blocks:
        for left,right in combinations(block,2):
            total=left+right
            mid=total//2 if total%2==0 else (shift-total//2)%period
            assert mid not in support
tile(35,33,[[9,20,21,0,11,26],[22,2,4,24,34,7],[5,25,1,8,31,33]])
tile(33,31,[[28,29,25,0,23,1,9,11],[2,21,22,8,7,32,30,4]])
