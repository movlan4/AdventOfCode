

def main():
    nums=[]
    with open("input.txt", "r") as f:
        for line in f:
            line = line.strip()
            nums.append(int(line))
    freq={}
    for i in nums:
        freq[i]=freq.get(i,0)+1
    a,b,c=sorted(freq,key = freq.get, reverse=True)[:3]
    print(a*b*c)

if __name__ == "__main__":
    main()