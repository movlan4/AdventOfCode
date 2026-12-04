

def main():
    ins=""
    with open("input.txt", "r") as f:
        for line in f:
            line = line.strip()
            ins=line
    g="roygbv"
    cnt=0
    curr=0
    ins="".join(sorted(ins,key=lambda ch : (-len(g) - 1 if ch == "r" else -g.index(ch))))
    for i in range(0,len(ins)):
        if(curr<g.index(ins[i])):
            cnt+=(g.index(ins[i])-curr)
        else:
            cnt+=(g.index(ins[i])-curr)+6
        curr=g.index(ins[i])
    print(cnt)


if __name__ == "__main__":
    main()