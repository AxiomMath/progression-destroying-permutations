def build(size, bias, extra, maps, interiors, short):
    tail=len(short);order=3*size+tail
    def plus(modulus,*vals):
        base={25:5,27:3}.get(modulus,modulus)
        result=0;place=1
        while place<modulus:
            result+=place*(sum(val//place for val in vals)%base)
            place*=base
        return result
    def add(*vals):return plus(size,*vals)
    def inverse(modulus,num):return next(val for val in range(modulus) if plus(modulus,val,num)==0)
    neg=[inverse(size,num) for num in range(size)]
    half={add(val,val):val for val in range(size)}
    shifts=[val for val in range(size) if add(val,val)>=size-tail]
    def cell(first,last):
        row,start=divmod(first,size);col,end=divmod(last,size)
        if row==col:
            vals=(interiors+[short])[row];modulus=len(vals)
            delta=plus(modulus,end,inverse(modulus,start))
            return row*size+plus(modulus,start,vals[delta])
        if row==3:return size*((col+1)%3)+add(end,neg[shifts[start]],bias[col-1])
        if col==3:return size*((row+2)%3)+add(start,shifts[end],bias[row])
        if col==(row+2)%3:return size*((row+1)%3)+add(neg[start],neg[end],extra[row])
        delta=add(end,neg[start])
        if delta in maps[row]:return 3*size+maps[row].index(delta)
        return size*((row+2)%3)+add(start,half[delta],bias[row])
    return [[cell(first,last) for last in range(order)] for first in range(order)]
def check(table):
    order=len(table);domain=list(range(order))
    assert all(len(row)==order and all(0<=num<order for num in row) for row in table)
    assert all(table[idx][idx]==idx for idx in domain)
    assert all(sorted(line)==domain for line in table+list(zip(*table)))
    tests=hits=0
    for first in domain:
        for mid in domain:
            for last in domain:
                same=table[table[first][mid]][last]==table[first][table[mid][last]]
                assert same==(first==mid==last),(order,first,mid,last)
                tests+=1;hits+=same
    print(order,tests,hits)
def smoke():
    data=[0,2,4,7,18,15,9,12,17,16,8,5,1,6,13,11,3,14,10]
    seed=[[(row+data[(col-row)%19])%19 for col in range(19)] for row in range(19)]
    check(seed)
    seed[0][1]=0
    try:check(seed)
    except AssertionError:pass
    else:raise RuntimeError
    try:check([[(2*row-col)%19 for col in range(19)] for row in range(19)])
    except AssertionError:pass
    else:raise RuntimeError

def small():
    seed=[0,9,6,7,15,4,19,17,14,5,2,13,11,18,21,8,3,16,12,20,10,1]
    def move(first,last):
        if last==21:return 21
        return (first//7+last//7)%3*7+(first+2**(first//7)*last)%7
    table=[[None]*22 for idx in range(22)]
    for first in range(21):
        for mid in range(22):table[first][move(first,mid)]=move(first,seed[mid])
    table[21]=[(val+7)%21 for val in range(21)]+[21]
    return table

records="""\
19 d78 08d b5947fi3gcahd8e62 4ac6ihfedg73289b5 ihc576f38dga4be29 0247if9chg8516db3ea 0247if9chg8516db3ea 0247if9chg8516db3ea 0487g6e5f2c3b1a9d
23 h6f 0g9 6kbcmaj7efghl89di 9mlheg6i7bf8cakjd dmcl6ghbaeji9k87f 048cgj1m9df526lbie3h7ka 048cgj1m9df526lbie3h7ka 09i4df8l3c7ag2jm651behk 0487g6e5f2c3b1a9d
25 df4 0k9 ef7n6ckamolhgi98bdj nko6cihb7fmaedg8l9j kaeoml8ighdnb7fc96j 05afkd72omliej491bgch863n 05afkd72omliej491bgch863n 05afkd72omliej491bgch863n 0247if9chg8516db3ea
27 bde 0nk dihek9p3bmacflqo768gjn452 f435pi2j9m87onakdqebcgl6h 8a3h4g7oj6pi5nc9kbqelmf2d 03q9cfn6a421dgjmp8eo5ibh7kl 03q9cfn6a421dgjmp8eo5ibh7kl 03q9cfn6a421dgjmp8eo5ibh7kl 05afkd72omliej491bgch863n
31 g6j 0r9 5739hndjcfmet6kbga8ouip4qls2r 7u8ia5lfdkhsmtrpqon3g4cje69b2 mf52bduaincsrl8t3kqpj7h94oge6 0akq9jl8is7nbug65dp4erf3m2th1oc 0k9fi7ug5peot31danj8schmr46b2lq 0dq4l38tbo6pg7rkm2hucsja1fe5ni9 02k18acemidn4qo53p6gb7fhjls9r
"""
smoke()
check(small())
for line in records.splitlines():
    size,*fields=line.split()
    size=int(size)
    bias,extra,*lists=[[int(char,36) for char in word] for word in fields]
    assert len(bias)==len(extra)==3 and len(lists)==7
    assert all(len(vals)==size for vals in lists[3:6])
    assert all(sorted(vals)==list(range(size-len(lists[-1]),size)) for vals in lists[:3])
    check(build(size,bias,extra,lists[:3],lists[3:6],lists[-1]))
