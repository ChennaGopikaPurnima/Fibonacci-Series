
#fibonacci series first 10 numbers

def generate_fibonacci(n):
    fib_series = []
    a, b = 0, 1
    for _ in range(n):
        fib_series.append(a)
        a, b = b, a + b
    return fib_series

# Generate the first 10 Fibonacci numbers
first_ten_fibonacci = generate_fibonacci(10)
print(first_ten_fibonacci)