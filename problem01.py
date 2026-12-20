def solve(ids):
    counts = {}
    for id in ids: counts[id] = counts.get(id, 0) + 1
    ids_by_count = sorted(counts.keys(), key=lambda id: counts[id], reverse=True)

    part1 = ids_by_count[0]  * ids_by_count[1] * ids_by_count[2]
    part2 = ids_by_count[-1]  * ids_by_count[-2] * ids_by_count[-3]

    print("Part 1", part1)
    print("Part 2", part2)

if __name__ == "__main__":
    with open("input/input01.txt") as f:
        ids = list(map(int, f.read().split()))

    solve(ids)
    