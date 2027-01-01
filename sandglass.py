def sandglass_rows(n):
    """Use distance from the middle to draw both halves in one loop.

    >>> list(sandglass_rows(3))
    ['* * * ', ' * * ', '  * ', ' * * ', '* * * ']
    >>> list(sandglass_rows(1))
    ['* ']
    >>> list(sandglass_rows(0))
    []
    """
    middle = n - 1
    for row in range(2 * n - 1):
        distance = abs(row - middle)
        # Each step away from the middle adds a star and removes a leading space.
        yield " " * (middle - distance) + "* " * (distance + 1)


n=int(input())
t=0
k=0
for i in range(1,n):
    t=n-i+1
    if t==1:
        break
    if i==1:
        row="* "*n
    else:
        row=" "*(i-1)+"* "*t
    print(row)

for i in range(1,n+1):
    k=n-i
    if i==1:
        row=" "*(n-1)+"* "
    elif i==n:
        row="* "*n
    else:
        row=" "*k+"* "*i
    print(row)
