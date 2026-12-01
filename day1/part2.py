from collections import Counter

def solution(filename):
    with open(filename, "r") as f:
        lines = f.readlines()

    res = Counter(lines).most_common()[:-4:-1]
    return int(res[0][0]) * int(res[1][0]) * int(res[2][0])

if __name__ == "__main__":
    print(solution("input.txt"))
