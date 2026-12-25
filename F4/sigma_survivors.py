for images in [(0,2,1),(0,2,1,4,3),(0,3,5,1,6,2,4)]:
    size = len(images)
    kept = set()
    for mid in range(size):
        for left in range(size):
            right = (2*mid-left)%size
            if left<right and (images[left]+images[right]-2*images[mid])%size==0:
                kept.add((left,mid,right))
    target = {(idx,0,size-idx) for idx in range(1,(size+1)//2)}
    if size==3: target.update([(0,1,2),(0,2,1)])
    assert kept==target
