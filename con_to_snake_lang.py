n=input().strip()
row=""
for i in range(len(n)):
    # Handle the first letter separately to avoid a leading underscore.
    # Later capitals each start a new part, so "HTTPServer" becomes "h_t_t_p_server".
    if i==0:
        row+=n[i].lower()
    elif n[i].isupper():
        a=n[i].lower()
        row+="_"+a
    else:
        row+=n[i]
print(row)
