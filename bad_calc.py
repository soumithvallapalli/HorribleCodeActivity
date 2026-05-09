
def do_math_1():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    ans = 0
    for i in range(a):
        ans += 1
    for i in range(b):
        ans += 1
    print("Result:", ans)


def do_math_2():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Result:", a - b)


def do_math_3():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Result:", a * b)


do_math_1()
do_math_2()
do_math_3()

