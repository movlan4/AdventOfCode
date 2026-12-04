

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
                for k in range(j+1,m):
                    if(gr[i][k]=='#'):
                        diff=k-j
                        if(i+diff<n and (gr[i+diff][j]=='#' and gr[i+diff][k]=='#')):
                            cnt+=1
    print(cnt)

if __name__ == "__main__":
    main()