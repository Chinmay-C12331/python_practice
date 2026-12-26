def hyphenate(text):
    """join places a hyphen between characters, so the last one has no extra dash.

    >>> hyphenate("cat")
    'c-a-t'
    >>> hyphenate("A")
    'A'
    >>> hyphenate("")
    ''
    """
    return "-".join(text)


w=input()
res=""
for i in range(len(w)):
    if i==len(w)-1:
        res=res+w[i]
    else:
        res=res+w[i]+"-"
       
print(res)
    
