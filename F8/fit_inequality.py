for level in range(12):
    size=8*2**level
    period=33*3**level
    half=16384
    required=period*((half+2*size-1)//(2*size)+1)-1
    available=(5 if level==0 else size//2)*half//2
    assert required<=available
