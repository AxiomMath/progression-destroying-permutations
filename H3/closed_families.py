from itertools import combinations_with_replacement
from math import comb
for order,stop in ((26,4),(34,5),(38,6)):
    for count in range(1,stop):
        print(order,count,max(sum(comb(val,2) for val in sizes)
            for sizes in combinations_with_replacement(range(9,order//2),count)
            if sum(sizes)-comb(count,2)<=order and
            (count==1 or 2*sizes[-1]+sizes[-2]-2<=order)))
