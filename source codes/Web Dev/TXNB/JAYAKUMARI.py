from collections import defaultdict, Counter
import sys
sys.setrecursionlimit(10**6)

# Helper function to read input.
def read_tree_and_colors():
    n = int(input())
    colors = list(map(int, input().split()))
    tree = [[] for _ in range(n)]
    for _ in range(n - 1):
        x, y = map(int, input().split())
        tree[x - 1].append(y - 1)
        tree[y - 1].append(x - 1)
    return n, colors, tree

def lomsat_gelral(n, colors, tree):
    # To store the answer for each node.
    answer = [0] * n
    # To avoid revisiting nodes.
    visited = [False] * n

    # DFS function to compute dominating colors.
    def dfs(node):
        visited[node] = True
        color_count = Counter([colors[node]])
        for neighbor in tree[node]:
            if not visited[neighbor]:
                sub_count = dfs(neighbor)
                # Merge sub_count into color_count.
                for c, cnt in sub_count.items():
                    color_count[c] += cnt
        # Find max frequency.
        max_freq = max(color_count.values())
        dominating_sum = sum(c for c, cnt in color_count.items() if cnt == max_freq)
        answer[node] = dominating_sum
        return color_count

    dfs(0)  # Root is node 0
    print(' '.join(map(str, answer)))

# Main code
n, colors, tree = read_tree_and_colors()
lomsat_gelral(n, colors, tree)
