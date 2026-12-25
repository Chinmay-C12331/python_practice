def shuffle_string(string, indexes_list):
    # complete this function\
    ls=[]
    res=''
    for _ in string:
        ls.append(_)
    for j in indices_list:
        i=int(j)
        res+=ls[i]
    return res
        
        

def shuffle_with_join(string, indexes_list):
    """Read positions from the argument in order and join the selected letters.

    >>> shuffle_with_join("cat", ["2", "0", "1"])
    'tca'
    >>> shuffle_with_join("cat", ["0", "0", "-1"])
    'cct'
    >>> shuffle_with_join("", [])
    ''
    """
    return "".join(string[int(index)] for index in indexes_list)


string = input()
indices_list = input().split()

result = shuffle_string(string, indices_list)
print(result)
