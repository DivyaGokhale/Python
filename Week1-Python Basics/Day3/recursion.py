def fact(n):
    if n<=1:
        return 1
    return n*fact(n-1)

print(fact(4))

def fib(n):
    first=0
    second=1
    if n==0:
        return 0
    if n==1:
        return 1
    return fib(n-1)+fib(n-2)

print(fib(3))