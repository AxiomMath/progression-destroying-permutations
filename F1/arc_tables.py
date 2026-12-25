def check(size, deficit, text):
    count = 2*size - deficit
    extras = ({2,3,6} if (size,deficit)==(4,1) else set(range(size,count)))
    cells = text.split()
    assert len(cells) == size**2
    sources, targets, arcs = [], [], set()
    for index, (sign, left, right) in enumerate(cells):
        row, col = divmod(index, size)
        first, second = int(left,16), int(right,16)
        assert sign in ('+','-') and first != second
        assert not {first,second} <= extras
        pairs = [(first,second)]
        if sign == '+': pairs.append((second,first))
        for source, target in pairs:
            assert (source,target) not in arcs
            arcs.add((source,target))
            sources.append((row,source))
            targets.append((col,target))
    required = [(index,label) for index in range(size) for label in range(count)]
    assert sorted(sources) == required == sorted(targets)
    return len(arcs)
