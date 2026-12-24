def factors_of_n(number):
    # complete this function
    res=''
    for i in range(1,number+1):
        if number%i==0:
           res+=str(i)+" "
    return res


def factors_by_pairs(number):
    """Find both factors of each pair by checking up to the square root.

    >>> factors_by_pairs(12)
    '1 2 3 4 6 12 '
    >>> factors_by_pairs(9)
    '1 3 9 '
    >>> factors_by_pairs(0)
    ''
    """
    from math import isqrt

    if number < 1:
        return ""

    small = []
    large = []
    for divisor in range(1, isqrt(number) + 1):
        if number % divisor == 0:
            small.append(divisor)
            partner = number // divisor
            if partner != divisor:  # Count a square root only once.
                large.append(partner)

    # For 12, the partners arrive as 12, 6, 4. Reverse them for ascending order.
    large.reverse()
    return " ".join(map(str, small + large)) + " "


number = int(input())
result = factors_of_n(number)
print(result)
