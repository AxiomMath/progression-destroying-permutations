from math import isqrt
bound=12096*8192
prime=bytearray(b'\1')*bound
for div in range(2,isqrt(bound)+1):
    if prime[div]:prime[div*div::div]=bytes((bound-1-div*div)//div+1)
total=0
for rank in range(2,15):
    half=2**(rank-1)
    gaps=[(max(42,4*half+1),12096*max(400,half)-1)]
    def remove(low,high):
        global gaps
        if low<=high:
            gaps=[(start,end) for left,right in gaps for start,end in
                  ((left,min(right,low-1)),(max(left,high+1),right)) if start<=end]
    if 5*((half+5)//6)<=half:remove(70*((half+17)//18)+69,5*half)
    for level in range(rank-3):
        size=8*2**level
        remove(66*3**level*((half+2*size-1)//(2*size)+1)-1,size*half)
    count=sum(prime.count(1,left,right+1) for left,right in gaps)
    if rank==2:
        count-=sum(prime[num] for num in range(45,4838400,4)
                   if num>672 and (num-672)**2>25600*num)
    for expnt in range(6,rank):
        size=2**expnt
        remove(112*3**(expnt-2)*(8*half//size+1),112*(size*half//8))
    assert all(right<10000000 for left,right in gaps)
    if rank>=13:assert not gaps
    print(rank,count)
    total+=count
print(total)
