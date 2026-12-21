def can_conver(b, l):
    n = len(b)
    for i in range(l):
        c = None
        for j in range(i, n, l):
            if b[j] == '?': continue
            if c is not None and b[j] != c:
                return False
            c = b[j]
    return True

def cover_size(b):
    l = 1
    while not can_conver(b, l): l += 1
    return l

if __name__ == "__main__":
    with open("input/input04.txt") as f:
        bs = f.read().split()
    print("Part 1:", sum(cover_size(b) for b in bs))
    print("Part 2:", cover_size("".join(bs)))