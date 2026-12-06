

def solve(barc):
    n = len(barc)
    for k in range(1, n + 1):
        fl = True
        for r in range(k):
            lst = None
            for idx in range(r, n, k):
                if barc[idx] != "?":
                    if lst is None:
                        lst = barc[idx]
                    elif lst != barc[idx]:
                        fl = False
                        break
            if not fl:
                break
        if fl:
            return k
    return n

def main():
    ans=0
    with open("input.txt", "r") as f:
        for line in f:
            line = line.strip()
            ans+=solve(line)
    print(ans)



if __name__ == "__main__":
    main()