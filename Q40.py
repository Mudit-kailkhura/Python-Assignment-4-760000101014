# Q40. Write a program to demonstrate how local variables behave when two different functions use variables with the same name.
def func1():
    x = 10
    print("func1 x =", x)

def func2():
    x = 20
    print("func2 x =", x)

func1()
func2()
