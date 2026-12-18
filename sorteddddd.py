n=int(input())
ls=[]
for _ in range(n):
    store=input().split()
    for i in store:
        ls.append(i)
# split() keeps each value as a string, so "10" sorts before "2".
s_ls=sorted(ls)
print(s_ls)
