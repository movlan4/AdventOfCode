def build(adj: dict):
    n = int(len(adj) ** 0.5)
    gr = [[""] * n for _ in range(n)]
    vis = set()

    start = ""
    for node in adj:
        if len(adj[node]) == 2:
            start = node
            break

    gr[0][0] = start
    vis.add(start)

    for nbr in adj[start]:
        gr[0][1] = nbr
        vis.add(nbr)
        break

    for col in range(2, n):
        prev = gr[0][col - 1]
        deg = 2 if col == n - 1 else 3
        for nbr in adj[prev]:
            if nbr not in vis and len(adj[nbr]) == deg:
                gr[0][col] = nbr
                vis.add(nbr)
                break

    for row in range(1, n):
        for col in range(n):
            above = gr[row - 1][col]
            for nbr in adj[above]:
                if nbr not in vis:
                    gr[row][col] = nbr
                    vis.add(nbr)
                    break

    return gr


def main():
    adj = {}
    with open("input.txt", "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            u, rest = line.split("-")
            if u not in adj:
                adj[u] = set()
            for v in rest.split(","):
                if v not in adj:
                    adj[v] = set()
                adj[u].add(v)
                adj[v].add(u)

    gr = build(adj)
    mid = len(gr) // 2
    print(gr[mid][mid])


if __name__ == "__main__":
    main()