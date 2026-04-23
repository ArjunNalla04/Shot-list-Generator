import sys
from collections import Counter
sys.setrecursionlimit(10**6)

def main():
    n = int(input())
    colors = list(map(int, input().split()))
    tree = [[] for _ in range(n)]
    for _ in range(n - 1):
        x, y = map(int, input().split())
        tree[x - 1].append(y - 1)
        tree[y - 1].append(x - 1)

    result = [0] * n
    visited = [False] * n

    def dfs(node):
        visited[node] = True
        color_count = Counter([colors[node]])
        for neighbor in tree[node]:
            if not visited[neighbor]:
                sub_count = dfs(neighbor)
                for c in sub_count:
                    color_count[c] += sub_count[c]
        max_freq = max(color_count.values())
        result[node] = sum(c for c in color_count if color_count[c] == max_freq)
        return color_count

    dfs(0)
    print(' '.join(map(str, result)))

if __name__ == "__main__":
    main()
