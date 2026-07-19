def gen_function(n):
    i=1
    while i<n:
        yield i
        i+=1

gen=gen_function(5)
for i in gen:
    print(i)

''' Generator expression '''
squares=(x*x for x in range(1,7))
for i in squares:
    print(i)

def next_num(n):
    for i in range(n):
        yield i

num=next_num(10000)
print(next(num))
print(next(num))

limit=next_num(3)
print(next(limit)) # 0
print(next(limit)) # 1
print(next(limit)) # 2
print(next(limit)) # StopIteration


while True:
    try:
        next_number=next(limit)
    except StopIteration: 
        print('Iteration Completed')
        break

''' StopIteration Exception occurs when iterator has no values left to return '''

