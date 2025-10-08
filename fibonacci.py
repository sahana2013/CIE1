limit = int(input("Enter the limit for Fibonacci series: "))
a, b = 0, 1
print(f"Fibonacci series up to {limit}:")
while a <= limit:
    print(a, end=' ')
    a, b = b, a + b
