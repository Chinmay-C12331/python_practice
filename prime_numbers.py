def is_prime(n):
    # compete this function
    ls=[]
    for i in range(2,n+1):
        is_p= True
        # Every composite number has a factor at or below its square root.
        # Add 1 because range excludes its stop value (for 49, check 7 too).
        for j in range(2,int(i**0.5)+1):
            if i%j==0:
                is_p=False
                break
        if is_p:
            ls.append(str(i))
    return " ".join(ls)


def primes_by_sieve(n):
    """List primes through n by crossing out multiples of each prime.

    >>> primes_by_sieve(1)
    ''
    >>> primes_by_sieve(2)
    '2'
    >>> primes_by_sieve(25)
    '2 3 5 7 11 13 17 19 23'
    """
    from math import isqrt

    if n < 2:
        return ""

    prime = [True] * (n + 1)
    prime[0] = prime[1] = False
    for p in range(2, isqrt(n) + 1):
        if prime[p]:
            # Smaller multiples of p were crossed out by smaller primes.
            for multiple in range(p * p, n + 1, p):
                prime[multiple] = False

    return " ".join(str(i) for i in range(2, n + 1) if prime[i])


n = int(input())

print(is_prime(n))
