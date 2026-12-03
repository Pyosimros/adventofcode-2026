from collections import deque 

def solution(filename):
    with open(filename, "r") as f:
        l = f.readlines()
    l = l[0].strip()

    order = ['r', 'v', 'b', 'g', 'y', 'o']
    d = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    count = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
    for c in l:
        count[c] += 1

    curr = 0
    res = 0
    for c in order:
        if count[c] == 0:
            continue
        
        dist = (d[c] - curr) % 6
        if dist == 0:
            dist = 6
        res += dist + (count[c] - 1) * 6 # add dist + num of repeats

        curr = d[c]
    return res
    
    

if __name__ == "__main__":
    print(solution("input.txt"))
