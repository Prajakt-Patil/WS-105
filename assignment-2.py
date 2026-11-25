
# 1. Even or Odd Function

def is_even(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(is_even(5))


# 2. Largest of Two Numbers

def largest(a, b):
    if a > b:
        return a
    else:
        return b

print(largest(10, 20))


# 3. Print Numbers

def print_numbers(n):
    for i in range(1, n + 1):
        print(i)

print_numbers(5)


# 4. Sum of Numbers

def sum_n(n):
    total = 0
    for i in range(1, n + 1):
        total = total + i
    return total

print(sum_n(5))


# 5. Multiplication Table

def table(n):
    for i in range(1, 11):
        print(n, "x", i, "=", n * i)

table(5)


# 6. Count Even Numbers

def count_even(numbers):
    count = 0
    for i in numbers:
        if i % 2 == 0:
            count = count + 1
    return count

print(count_even([1, 2, 3, 4, 6]))


# 7. Find Maximum Without max()

def find_max(numbers):
    largest = numbers[0]

    for i in numbers:
        if i > largest:
            largest = i

    return largest

print(find_max([10, 25, 5, 40, 15]))


# 11. FizzBuzz

def fizzbuzz():
    for i in range(1, 101):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

fizzbuzz()


# 12. Palindrome Checker

def palindrome(s):
    if s == s[::-1]:
        return True
    else:
        return False

print(palindrome("madam"))


# 13. Count Vowels

def count_vowels(s):
    count = 0

    for i in s:
        if i in "aeiouAEIOU":
            count = count + 1

    return count

print(count_vowels("hello"))


# 14. Second Largest Number Without sort()

def second_largest(numbers):
    first = float('-inf')
    second = float('-inf')

    for i in numbers:
        if i > first:
            second = first
            first = i
        elif i > second and i != first:
            second = i

    return second

print(second_largest([10, 20, 40, 30, 50]))


# 15. Guessing Game

import random

def guessing_game():
    number = random.randint(1, 10)

    while True:
        guess = int(input("Guess a number between 1 and 10: "))

        if guess == number:
            print("Correct Guess!")
            break
        else:
            print("Try Again!")

guessing_game()


# 16. Grade Calculator

def grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

print(grade(85))
