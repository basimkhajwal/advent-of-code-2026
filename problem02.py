order = "roygbv"
to_idx = { c:i for i,c in enumerate(order) }
k = len(order)

def part1(ws):
    pos = 0
    for w in ws:
        pos += 1                               # always move at least one
        pos += (to_idx[w] + k - (pos % k)) % k # move until pos % k == w
    return pos

def part2(ws):
    counts = [0] * k
    for w in ws: counts[to_idx[w]] += 1
    # jump by k for each waypoint same as current pos
    t = sum(counts) * k
    # pay the cost of switching to the furthest from 0 that we went
    for i in range(1, k):
        if counts[i]:
            t -= k-i
            break
    return t

if __name__ == "__main__":
    with open("input/input02.txt") as f:
        ws = f.read().strip()

    print("Part 1", part1(ws))
    print("Part 2", part2(ws))