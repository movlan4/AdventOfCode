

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


nums=set()
def rec(ops: list,num=0, idx=0):
    if idx==3:
        nums.add(num)
        return
    rec(ops,num,idx+1)
    for i in range(len(ops)):
        numk=num
        numk=tr(numk,ops[i])
        rec(ops,numk,idx+1)


def main():
    ops=[]
    with open("input.txt", "r") as f:
        for line in f:
            line = line.strip()
            ops=list(map(str,line.split()))
    rec(ops)
    print(sum(nums))


if __name__ == "__main__":
    main()