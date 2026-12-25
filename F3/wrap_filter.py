from math import gcd
size=756
first=[0,0,1,0,1,1,2]
second=[0,0,1,1]
last=[22,12,5,1,18,23,13,6,20,19,3,26,16,9,14,7,21,11,4,0,17,10,24,2,25,15,8]
values=range(size)
crt={(num%7,num%4,num%27):num for num in values}
perm=[crt[3*num%7,(num+first[num%7])%4,(last[num%27]+second[num%4])%27] for num in values]
assert sorted(perm)==list(values)
assert all((perm[end]+perm[(2*mid-end)%size]-2*perm[mid])%size
           for end in values for mid in values if end!=mid)
spans=[]
for rem in values:
    if gcd(rem,size)!=1:continue
    diff=[0]*size
    for num in range(rem):
        diff[num]+=1
        diff[perm[num]]-=1
    sums=[]
    total=0
    for idx in values:
        total+=diff[idx*rem%size]
        sums.append(total)
    assert total==0
    spans.append(max(sums)-min(sums))
    flow=[0]*size
    for idx in values:flow[idx*rem%size]=sums[idx]-min(sums)
    assert all(flow[num]-flow[(num-rem)%size]==diff[num] for num in values)
print(len(spans),max(spans))
