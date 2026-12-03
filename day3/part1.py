def solution(filename):
    with open(filename, "r") as f:
        grid = []
        for l in f:
            grid.append(l.strip())

    def search(r, c):
        squares = 0
        o_r = r
        o_c = c
        r += 1
        c += 1
        while r < len(grid) and c < len(grid[0]):
            if grid[r][c] == '#' and grid[o_r][c] == '#' and grid[r][o_c] == '#':
                squares += 1
            r += 1
            c += 1
        return squares

    ROWS, COLS = len(grid), len(grid[0])
    res = 0
    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] == '#':
                res += search(r, c)
                
    return res

if __name__ == "__main__":
    print(solution("input.txt"))
