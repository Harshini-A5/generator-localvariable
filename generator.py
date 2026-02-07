#Generators
'''no tuple comprehension in above cases,if we remove those braces and keep paranthesis then the outcome is generator'''
#a=[exp for variable in collection/range]
'''a=[i for i in range(16)]
print(a)'''

'''a=(i for i in range(21))
print(a)
print(*a)
print(type(a))'''

'''a=( i for i in range(21))
print(a)
print(list(a))
print(type(a))'''

'''a=( i for i in range(21))
print(a)
print(tuple(a))
print(type(a))'''

'''a=( i for i in range(21))
print(a)
print(set(a))
print(type(a))'''

'''a=( i for i in range(21))
print(a)
print(dict(a))#error-dict is keyvalue pair 
print(type(a))'''

'''a=(i for i in range(21))
print(a)
print(**a)#error it is not a generator it is argumrent a mapping
print(type(a))'''

#generators
'''A generator is also a function which can be used as an itterator(loop) by producing group of values,where we use yield keyword'''
#yield V/s return
'''return will turminate the function where as yield can pass the function and go on with every successive iteration'''
'''a,b=[int(x) for x in input("enter the values:").split()]
def check(a,b):
    while a<b:
        yield a
        a=a+1
        yield a
print(check(a,b))'''

'''a,b=[int(x) for x in input("enter the values:").split()]
def check(a,b):
    while a<b:
        yield a
        a=a+1
        yield a
print(*check(a,b))'''



'''a,b=[int(x) for x in input("enter the values:").split()]
def check(a,b):
    while a<b:
        #yield a
        a=a+1
        return a
print(*check(a,b))#error * used only for generator'''

'''a,b=[int(x) for x in input("enter the values:").split()]
def check(a,b):
    while a<b:
        #yield a
        a=a+1
        return a
print(check(a,b))'''


'''a,b=[int(x) for x in input("enter the values:").split()]
def check(a,b):
    while a<b:
        yield a
        a=a+1
        #yield a
print(*check(a,b))'''


#difference betweeen yield and return
'''def mygen():
    return "python"
    return "java"
    return "c"
print(mygen())'''


'''def mygen():
    return "python"
    #return "java"
    #return "c"
print(*mygen())'''


'''def mygen():
    return "python","java","c"
    #return "java"
    #return "c"
print(*mygen())#we can use * for return for acceesing multiple values'''

'''def mygen():
    yield "python"
    yield "java"
    yield "c"
print(*mygen())'''

#next->used to access the value one by one while using yield in generators
'''def mygen():
    yield "python"
    yield "java"
    yield "c"
print(*mygen())
s=mygen()
print(next(s))
print(next(s))
print(next(s))
print(next(s))#error->iteration is completed'''



