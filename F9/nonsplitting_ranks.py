def rank(index):
    return (3**index).bit_length() - 1
assert [size for size in range(1, 53)
        if all(rank(part) + rank(size-part) != rank(size)
               for part in range(1, size))] == [1, 2, 7, 12]
