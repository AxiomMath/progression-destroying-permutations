from itertools import permutations

def works(images):
    size = len(images)
    return (sorted(images) == list(range(size)) and
            all((images[left]+images[(2*mid-left)%size]-2*images[mid])%size
                for mid in range(size) for left in range(size) if left!=mid))

for size in (5,7):
    assert not any(map(works,permutations(range(size))))
for images in [
    [0,3,8,9,4,6,10,1,7,5,2],
    [4,9,8,6,10,11,7,2,0,5,12,3,1],
    [15,1,7,14,2,13,8,10,11,4,12,0,6,5,9,16,3],
    [6,24,1,8,19,5,17,3,2,9,14,11,20,16,7,18,15,27,26,21,25,12,22,13,23,28,0,4,10],
    [16,0,3,15,23,29,6,9,1,25,8,21,5,12,11,26,18,24,28,4,22,10,19,2,14,13,7,30,27,17,20]]:
    assert works(images)
images = [1,0]+[pow(item,-1,41) for item in range(2,41)]
images[3],images[40] = images[40],images[3]
images[14],images[36] = images[36],images[14]
assert works(images)
