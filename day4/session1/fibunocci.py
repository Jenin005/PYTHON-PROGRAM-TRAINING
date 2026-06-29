def rec(n):
    if n>100:
        return n-10
    else:
        return rec(rec(n+11))
n=int(input())
print(rec(n))