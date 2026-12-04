def check(i,j,k,z,a1,b1,a2,b2):
    if (k, z) < (a1, b1) and (i, j) < (k, z) and (i, j) < (a1, b1) and (i, j) < (a2, b2):
        return 1
    return 0
def main():
    gr=[]
    with open("input.txt", "r") as f:
        for line in f:
            line = line.strip()
            gr.append(line)
    n=len(gr)
    m=len(gr[0])
    cnt=0
    for i in range(n):
        for j in range(m):
            if(gr[i][j]=='#'):
                for k in range(i,n):
                    for z in range(m):
                        if (k > i or (k == i and z > j)) and gr[k][z] == "#":
                            diff1=z-j
                            diff2=k-i
                            a1, b1 = i + diff1, j - diff2
                            a2, b2 = k + diff1, z - diff2
                            if(check(i,j,k,z,a1,b1,a2,b2) and
                                    0 <= a1 < n
                                    and 0 <= b1 < m
                                    and 0 <= a2 < n
                                    and 0 <= b2 < m
                                    and gr[a1][b1] == "#"
                                    and gr[a2][b2] == "#" ):
                                cnt+=1
                            c1, d1 = i - diff1, j + diff2
                            c2, d2 = k - diff1, z + diff2
                            if (
                                    0 <= c1 < n
                                    and 0 <= d1 < m
                                    and 0 <= c2 < n
                                    and 0 <= d2 < m
                                    and gr[c1][d1] == "#"
                                    and gr[c2][d2] == "#"
                                    and check(i,j,k,z,c1,d1,c2,d2)
                            ):
                                cnt+=1

    print(cnt)

if __name__ == "__main__":
    main()