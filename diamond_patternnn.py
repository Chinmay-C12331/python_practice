n=int(input())
# Each row loses one leading space and gains two inside, moving both edges outward by one.
for i in range(n):
        row=" "*(n-i-1)+"/"+"  "*i+'\\'
        print(row)
        
for j in range(n):
    row=" "*(j)+"\\"+"  "*(n-j-1)+'/'
    print(row)
    
