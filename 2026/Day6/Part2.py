def build(adj: dict):
    n = int(len(adj) ** 0.5)
    gr = [[""] * n for _ in range(n)]
    vis = set()

    st = ""
    for node in adj:
        if len(adj[node]) == 2:
            st = node
            break

    gr[0][0] = st
    vis.add(st)

    for nbr in adj[st]:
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


def orient(x: int, y: int, n: int):
    return [
        (x, y),
        (n - 1 - y, x),
        (n - 1 - x, n - 1 - y),
        (y, n - 1 - x),
        (n - 1 - x, y),
        (x, n - 1 - y),
        (y, x),
        (n - 1 - y, n - 1 - x),
    ]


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
    n = len(gr)

    pos = {}
    for y in range(n):
        for x in range(n):
            pos[gr[y][x]] = (x, y)
    tar = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }
    for k in range(8):
        tx1, ty1 = orient(pos["1"][0], pos["1"][1], n)[k]
        dx = tar["1"][0] - tx1
        dy = tar["1"][1] - ty1

        ok = True
        for id in tar:
            lx, ly = pos[id]
            tx, ty = orient(lx, ly, n)[k]
            if (tx + dx, ty + dy) != tar[id]:
                ok = False
                break

        if ok:
            lx, ly = pos["2026"]
            tx, ty = orient(lx, ly, n)[k]
            print(f"{tx + dx},{ty + dy}")
            break


if __name__ == "__main__":
    main()