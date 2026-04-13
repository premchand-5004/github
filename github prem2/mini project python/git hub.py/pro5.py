def odd_numbers(n):
    print("odd Numbers series:")
    for i in range(1, n+1, 2):
        print(i, end="")
    print()

def fibonacci(n):
    print("Fibonacci series:")
    a, b = 0, 1
    for i in range(n):
        print(a, end="")
        a, b = b, a+b
    print()