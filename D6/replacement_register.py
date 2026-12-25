register = """
11,1 13,1 17,0,0,4 19,17 23,15 29,1,1,5 31,1 37,26 41,0,0,32
43,40 47,15 53,39 59,8 61,14 67,14 71,23 73,8 79,20
83,24 89,24 97,16 101,61 103,15 107,26 109,61 113,17 127,31
131,6 137,33 139,6 149,40 151,31 157,37 163,15 167,53 173,19
179,8 181,13 191,19 193,36 197,45 199,40 211,25 223,15 227,6
229,42 233,17 239,19 241,36 251,18 257,20 263,14 269,8 271,32
277,49 281,21 283,6 293,19 307,25 311,23 313,24 317,13 331,14
337,14 347,17 349,31 353,14 359,19 367,15 373,36 379,16 383,15
389,48 397,16 401,42 409,24 419,6 421,26 431,21 433,18 439,36
443,15 449,42 457,36 461,42 463,8 467,15 479,13 487,15 491,18
499,14 503,80 509,8 521,24 523,42 541,47 547,36 557,57 563,14
569,38 571,25 577,8 587,15 593,20 599,21 601,25 607,38 613,48
617,17 619,6 631,47 641,48 643,6 647,15 653,45 659,18 661,16
673,18 677,19 683,13 691,6 701,39 709,16 719,23 727,15 733,26
739,25 743,26 751,37 757,40 761,13 769,17 773,19 787,6 797,19
809,54 811,6 821,38 823,8 827,13 829,13 839,22 853,31 857,24
859,17 863,15 877,48 881,24 883,15 887,62 907,15 911,34 919,40
929,13 937,18 941,19 947,15 953,39 967,8 971,24 977,21 983,15
991,31 997,31 1009,25 1013,47 1019,18 1021,16 1031,14 1033,25 1039,34
1049,39 1051,20 1061,14 1063,34 1069,75 1087,8 1091,6 1093,48 1097,20
1103,15 1109,39 1117,36 1123,15 1129,42 1151,13 1153,18 1163,17 1171,41
1181,8 1187,17 1193,24 1201,20 1213,48 1217,22 1223,37 1229,37 1231,45
1237,23 1249,17 1259,29 1277,39 1279,32 1283,32 1289,21 1291,13 1297,8
1301,39 1303,13
"""
recipes = [tuple(map(int, token.split(','))) for token in register.split()]

from hashlib import sha256
from math import isqrt

def check(recipes):
    primes = [num for num in range(8, 1307)
              if all(num % div for div in range(2, isqrt(num)+1))]
    if [key[0] for key in recipes] != primes:
        raise ValueError('prime keys')
    tables = {}
    count = 0
    data = bytearray()
    for mod, arg, *extra in recipes:
        moves = [(3, arg)]
        if extra:
            left, right = extra
            moves.append((left, right))
        labels = list(range(mod))
        for left, right in moves:
            if not (0 <= left < mod and 0 <= right < mod and left != right):
                raise ValueError(('transposition', mod))
            labels = [right if val == left else left if val == right else val
                      for val in labels]
        row = [-1]*mod
        for num in range(mod):
            val = 1-num if num <= 1 else next(
                mul for mul in range(1, mod) if num*mul % mod == 1)
            row[labels[num]] = labels[val]
        if sorted(row) != list(range(mod)) or any(row[row[num]] != num for num in range(mod)):
            raise ValueError(('permutation or square', mod))
        for mid in range(mod):
            for step in range(1, mod):
                if (row[(mid-step)%mod]+row[(mid+step)%mod]-2*row[mid]) % mod == 0:
                    raise ValueError(('survivor', mod, mid, step))
                count += 1
        tables[mod] = row
        data.extend((str(mod)+':'+','.join(map(str,row))+'\n').encode('ascii'))
    print(len(primes), primes[0], primes[-1], count, len(data))
    print(sha256(data).hexdigest())
    return tables

tables = check(recipes)
