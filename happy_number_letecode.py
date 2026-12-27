class Solution:
    def isHappy(self, n: int) -> bool:
        while n!=1 and n!=4:
            sum=0
            while n!=0:
                dig=n%10
                sum=sum+dig**2
                n=n//10
            n=sum
        return n==1
        


def is_happy_with_set(n):
    """Track previous totals so we can detect a cycle without knowing it contains 4.

    >>> is_happy_with_set(19)
    True
    >>> is_happy_with_set(2)
    False
    >>> is_happy_with_set(1)
    True
    >>> is_happy_with_set(0)
    False
    """
    seen = set()
    while n > 1:
        if n in seen:
            return False  # The same number always leads to the same next total.
        seen.add(n)
        n = sum(int(digit) ** 2 for digit in str(n))
    return n == 1
