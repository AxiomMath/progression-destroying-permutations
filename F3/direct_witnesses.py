cases={
17:[38,15,35,66,52,42,51,56,64,5,30,27,37,60,29,13,28,11,22,61,34,4,1,25,67,3,12,55,47,46,31,32,40,41,6,10,65,45,63,24,36,7,58,17,0,8,57,21,19,44,20,18,50,49,26,2,14,54,48,16,23,43,33,62,53,59,9,39],
19:[41,75,48,19,56,11,64,12,66,2,61,22,9,32,1,0,31,46,47,52,71,69,39,73,59,57,3,55,74,14,45,60,21,10,16,23,28,42,27,4,43,54,62,58,70,72,29,34,7,35,68,38,30,36,51,40,8,49,6,53,17,20,26,24,13,50,18,37,67,44,33,25,65,15,63,5]}
for prime,images in cases.items():
    def other(mid,end):return (end//prime)*prime+(2*mid-end)%prime
    indices=range(4*prime)
    assert sorted(images)==list(indices)
    for mid in indices:
        for end in indices:
            if end!=mid:assert images[other(mid,end)]!=other(images[mid],images[end])
