''' Template function '''
def decorator_function(function):
    @wraps(function)
    def inner_function(*args,**kwargs):
        # before 
        result=function(*args,**kwargs)
        # after 
        return result
    return inner_function

def greet(fn):
    def mfn():
        print('Good day')
        fn()
        print('Thank you')
    return mfn

@greet
def sum():
    sum=0
    i=1
    n=int(input("Enter value of n: "))
    while i<=n:
        sum+=i
        i+=1
    print(sum)

sum()
# greet(sum)() - Alternate syntax if @greet is not mentioned