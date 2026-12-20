def count_squares(grid, vi, vj):
    N = len(grid)
    offsets = [ (0, 0), (vi, vj), (vj, -vi), (vi + vj, vj - vi) ]
    min_i_offset = min(o_i for o_i, _ in offsets)
    max_i_offset = max(o_i for o_i, _ in offsets)
    min_j_offset = min(o_j for _, o_j in offsets)
    max_j_offset = max(o_j for _, o_j in offsets)

    cnt = 0
    for i in range(max(0,-min_i_offset), N - max_i_offset):
        for j in range(max(0,-min_j_offset), N - max_j_offset):
            viable = True
            for r, c in offsets:
                if grid[i+r][j+c] == '.':
                    viable = False
                    break
            if viable: cnt += 1
    return cnt

def part1(grid):
    N = len(grid)
    cnt = 0
    for n in range(1, N):
        cnt += count_squares(grid, 0, n)
    return cnt

def part2(grid):
    N = len(grid)
    cnt = 0
    for vi in range(0, N):
        for vj in range(1, N):
            cnt += count_squares(grid, vi, vj)
    return cnt

if __name__ == "__main__":
    with open("input/input03.txt") as f:
        grid = f.read().split()
    print("Part 1", part1(grid))
    print("Part 2", part2(grid))