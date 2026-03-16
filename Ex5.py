# Ex5.py
def factorial_while(n):
    result = 1
    while n > 0:
        result *= n
        n -= 1
    return result

def factorial_for(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result

num = int(input("please enter a number："))
print("result of while：", factorial_while(num))
print("result of for：", factorial_for(num))
