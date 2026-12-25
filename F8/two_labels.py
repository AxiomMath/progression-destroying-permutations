lists=[[0,2,1,3],[0,2,3,5,4,1],[6,5,7,1,3,0,2,4],
       [0,2,3,6,5,1,8,4,7,9],[7,0,10,3,1,11,2,4,9,5,8,6],
       [9,5,3,11,8,6,10,13,7,12,1,2,0,4]]
for length,images in enumerate(lists,2):
    sites=range(2*length)
    assert sorted(images)==list(sites)
    for first in sites:
        for middle in sites:
            last_scalar=2*(middle%length)-first%length
            if first==middle or not 0<=last_scalar<length: continue
            last=(first//length)*length+last_scalar
            assert (images[first]//length!=images[last]//length or
                    images[first]%length+images[last]%length!=2*(images[middle]%length))
