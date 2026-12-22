def get_first_upper_letter(string):
    # complete this function
    ls=[]
    res=''
    for j in string:
        ls.append(j)
    for i in range(len(ls)):
        if ls[i].isupper():
            res=ls[i]
            break
    return res


def first_upper_with_next(string):
    """Scan characters directly. next stops at the first match or returns ''.

    >>> first_upper_with_next('abcDefG')
    'D'
    >>> first_upper_with_next('123abc')
    ''
    >>> first_upper_with_next('')
    ''
    """
    return next((ch for ch in string if ch.isupper()), '')


string = input()
upper_case_character = get_first_upper_letter(string)
print(upper_case_character)
