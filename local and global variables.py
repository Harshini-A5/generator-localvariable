#Global and Local variables
'''a variable inside and outside a function is called global and local variables
a variable is defined above the function and is accessible to the entire global space is called global variable and a variable inside the function is called localvariable'''
#global variable
'''a=2
def check():
    print("inside value is:",a)
check()
print("outside value is:",a)'''


'''a=5
def check1():
    a=5
    a=a**2
    print("inside value is:",a)
check1()
print("outside value is:",a)'''

#global & local variable
'''a=4
def check2():
    a=5#local variable
    print("inside value is:",a)
    a=10#local variable
    print("updared values:",a+5)
    b=13#local variable
    print("b value is:",b)
check2()
print("a value is:",a)
print("b value is:",b)#error b is local '''

'''a=4
b=10
def check2():
    a=5#local variable
    print("inside value is:",a)
    a=10#local variable
    print("updared values:",a+5)
    b=13#local variable
    print("b value is:",b)
check2()
print("a value is:",a)
print("b value is:",b)'''


#usage of global keyword-scope of the variables
'''when user wants to access the global variable inside the function directly and carry forward the updated value even outside the function then we need to use global keyword'''
'''a=8
def final():
    global a,b
    print("inside value is:",a)
    a=4
    print("updated value is:",a)
    #global b
    b=15
    b+=a
    print("value of b is:",b)
final()
print("outside a value is:",a)
print("outside b value is:",b)'''
