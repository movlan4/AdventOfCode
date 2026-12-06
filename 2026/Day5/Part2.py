from collections import deque

def tr(curr: int, op: str):
    if '*' in op:
        curr=curr*int(op[2:len(op)-1])
    elif '/' in op:
        curr=curr//int(op[2:len(op)-1])
    elif "->" in op:
        s=str(curr)
        curr = int(str(curr).replace(op[1], op[4]))
    elif "oct" in op:
        curr=int(oct(curr)[2:])
    elif "bksp" in op:
        curr//=10
    else:
        curr=int(str(curr)+op[1:len(op)-1])
    return curr


nums={0}
def bfs(ops: list):
    vis = {0}
    q = deque([0])
    while q:
        curr = q.popleft()
        for op in ops:
            nxt = tr(curr, op)
            if 0 <= nxt <= 9999 and nxt not in nums:
                nums.add(nxt)
                q.append(nxt)


def main():
    ops=[]
    with open("input.txt", "r") as f:
        for line in f:
            line = line.strip()
            ops=list(map(str,line.split()))
    bfs(ops)
    print(sum(nums))


if __name__ == "__main__":
    main()