# Hacktoberfest 2021 Contribution
# Author: Aashi Asati
# GitHub: https://github.com/aashiasati17

# ---------------------------
# 1. Hello World
# ---------------------------
def hello_world():
    print("Hello, Hacktoberfest 2021! 🎉 - from Aashi")

# ---------------------------
# 2. Factorial
# ---------------------------
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)

# ---------------------------
# 3. Palindrome Checker
# ---------------------------
def is_palindrome(text: str) -> bool:
    return text == text[::-1]

# ---------------------------
# 4. Fibonacci Series
# ---------------------------
def fibonacci(n):
    series = [0, 1]
    while len(series) < n:
        series.append(series[-1] + series[-2])
    return series

# ---------------------------
# 5. Simple Calculator
# ---------------------------
def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b): return a / b if b != 0 else "Infinity"

# ---------------------------
# Main Execution
# ---------------------------
if name == "main":
    # Hello World
    hello_world()

    # Factorial Example
    num = 5
    print(f"\nFactorial of {num} is {factorial(num)}")

    # Palindrome Example
    word = "madam"
    if is_palindrome(word):
        print(f"\n'{word}' is a palindrome ✅")
    else:
        print(f"\n'{word}' is not a palindrome ❌")

    # Fibonacci Example
    n = 10
    print(f"\nFirst {n} terms of Fibonacci series: {fibonacci(n)}")

    # Calculator Example
    x, y = 10, 5
    print(f"\n{x} + {y} = {add(x, y)}")
    print(f"{x} - {y} = {subtract(x, y)}")
    print(f"{x} * {y} = {multiply(x, y)}")
    print(f"{x} / {y} = {divide(x, y)}")
