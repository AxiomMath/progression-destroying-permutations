subspace = range(729)
powers = [3**index for index in range(7)]
def add(left, right):
    return sum(unit*((left//unit + right//unit) % 3) for unit in powers)
def neg(value):
    return sum(unit*((-(value//unit)) % 3) for unit in powers)
reps = [3,14,29,31,32,40,41,52,53,87,92,102,109,122,123,135,142,148,156,
        243,246,248,249,251,253,258,263,271,275,276,289,307,308,311,314,
        318,321,324,326,332,341,343,345,348,351,359,364,365,378,389,391,
        396,398,400,403,408,412,415,427,431,432,440,452,457,468,472,475,476,478]
block = {0} | set(reps) | {neg(value) for value in reps}
assert block <= set(subspace) and len(block) == 139
assert 0 in block and block == {neg(value) for value in block}
used = [set() for _ in subspace]
output = []
repairs = 0
def put(left, right):
    assert right not in used[left] and left not in used[right]
    used[left].add(right)
    used[right].add(left)
    return left, right
for center in subspace:
    free = sorted(point for shift in block
                  if (point := add(center, shift)) not in block and point != center)
    matching = []
    assert len(free) % 2 == 0
    while free:
        left = free.pop()
        index = next((pos for pos in range(len(free)-1, -1, -1)
                      if free[pos] not in used[left]), None)
        if index is not None:
            matching.append(put(left, free.pop(index)))
            continue
        right = free.pop()
        move = next(((pos, first, second) for pos, edge in enumerate(matching)
                     for first, second in (edge, edge[::-1])
                     if first not in used[left] and second not in used[right]), None)
        assert move is not None
        pos, first, second = move
        used[first].remove(second)
        used[second].remove(first)
        matching[pos] = put(left, first)
        matching.append(put(right, second))
        repairs += 1
    output.append(matching)
assert (repairs, sum(map(len, output))) == (1278, 40710)
seen = [set() for _ in range(2187)]
for center in range(2187):
    window = {add(center, shift) for shift in block} - block
    if center < 729:
        matching = output[center]
        partner = dict(matching + [edge[::-1] for edge in matching])
        assert len(partner) == 2*len(matching) and center not in partner
        if center not in block:
            partner[center] = center
    else:
        partner = {point: add(add(center, center), neg(point)) for point in window}
    assert set(partner) == window
    for point, mate in partner.items():
        assert partner[mate] == point and mate not in seen[point]
        seen[point].add(mate)
complement = set(range(2187)) - block
assert len(complement) == 2048
assert all(len(seen[point]) == len(block) and point in seen[point]
           for point in complement)
print('PASS', sum(map(len, seen)))
