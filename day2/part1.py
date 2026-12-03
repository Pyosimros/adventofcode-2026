def solution(filename):
    d = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}
    with open("input.txt", "r") as f:
        l = f.readlines()
    l = l[0].strip()

    prev = 'r'
    res = 0
    for c in l:
        res += (d[c] - d[prev] - 1) % 6 + 1
        prev = c
    return res

if __name__ == "__main__":
    print(solution("input.txt"))
