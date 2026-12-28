class Solution:
    def addDigits(self, num: int) -> int:
        sum=0
        while num!=0:
            dig=num%10
            sum+=dig
            num=num//10
            if sum>9 and num==0:
                num=sum
                sum=0
        return sum


def digital_root(num: int) -> int:
    """Return the repeated digit sum of a nonnegative integer.

    >>> digital_root(38)
    2
    >>> digital_root(18)
    9
    >>> digital_root(0)
    0
    """
    if num == 0:
        return 0

    # Adding digits keeps the same remainder modulo 9 (38 and 11 both leave 2).
    # A positive multiple of 9 ends at 9, even though its remainder is 0.
    remainder = num % 9
    return 9 if remainder == 0 else remainder
