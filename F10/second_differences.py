values=[0,0,1,0,1,1,4,6,6,3,5,3,5,2,2,4]
assert all((values[end]+values[(2*mid-end)%16]-2*values[mid])%7
           for end in range(16) for mid in range(16) if end!=mid)
