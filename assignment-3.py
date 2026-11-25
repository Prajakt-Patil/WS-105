
#  DATA TYPES
# 1. Find Data Type of Every Value in a List

values = [10, 10.5, "Hello", True, 5j]

for i in values:
    print(i, type(i))


# 2. Convert Nested List into Tuple of Tuples

my_list = [[1, 2], [3, 4], [5, 6]]

result = tuple(tuple(i) for i in my_list)

print(result)


# 3. Remove Duplicates While Preserving Order

my_list = [1, 2, 3, 2, 4, 1, 5]

result = []

for i in my_list:
    if i not in result:
        result.append(i)

print(result)

# 2. OPERATORS

# 4. Check Whether Number is Power of 2

n = 16

if n > 0 and (n & (n - 1)) == 0:
    print("Power of 2")
else:
    print("Not Power of 2")


# 5. Swap Two Numbers Using XOR

a = 10
b = 20

a = a ^ b
b = a ^ b
a = a ^ b

print("a =", a)
print("b =", b)


# 6. Divisible by Both 4 and 6

n = 24

if n % 4 == 0 and n % 6 == 0:
    print("Divisible by both")
else:
    print("Not divisible by both")


# 7. Electricity Bill Calculation

units = int(input("Enter electricity units: "))

if units <= 100:
    bill = units * 3
elif units <= 200:
    bill = 100 * 3 + (units - 100) * 5
else:
    bill = 100 * 3 + 100 * 5 + (units - 200) * 8

print("Electricity Bill =", bill)

# 3. CONDITIONAL STATEMENTS

# 8. Check Whether Three Sides Form a Triangle

a = 5
b = 6
c = 7

if a + b > c and a + c > b and b + c > a:
    print("Valid Triangle")
else:
    print("Invalid Triangle")


# 9. Find Type of Triangle

a = 5
b = 5
c = 5

if a == b and b == c:
    print("Equilateral Triangle")
elif a == b or b == c or a == c:
    print("Isosceles Triangle")
else:
    print("Scalene Triangle")


# 10. Simple ATM Menu

balance = 5000

while True:
    print("\n1. Withdraw")
    print("2. Deposit")
    print("3. Balance")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        amount = int(input("Enter amount: "))
        if amount > 0 and amount <= balance:
            balance = balance - amount
            print("Withdraw Successful")
        else:
            print("Invalid Amount")

    elif choice == 2:
        amount = int(input("Enter amount: "))
        if amount > 0:
            balance = balance + amount
            print("Deposit Successful")
        else:
            print("Invalid Amount")

    elif choice == 3:
        print("Balance =", balance)

    elif choice == 4:
        break

    else:
        print("Invalid Choice")


# 11. Calculate Income Tax Based on Slabs
# Example tax slabs used for this program:
# Up to 3,00,000 = No Tax
# 3,00,001 to 6,00,000 = 5%
# 6,00,001 to 9,00,000 = 10%
# Above 9,00,000 = 15%

income = int(input("Enter annual income: "))

if income <= 300000:
    tax = 0
elif income <= 600000:
    tax = (income - 300000) * 0.05
elif income <= 900000:
    tax = 300000 * 0.05 + (income - 600000) * 0.10
else:
    tax = 300000 * 0.05 + 300000 * 0.10 + (income - 900000) * 0.15

print("Income Tax =", tax)


# 12. Menu Driven Calculator

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter choice: "))

if choice == 1:
    print("Result =", a + b)
elif choice == 2:
    print("Result =", a - b)
elif choice == 3:
    print("Result =", a * b)
elif choice == 4:
    if b != 0:
        print("Result =", a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid Choice")

# 4. LOOPS
# 13. Print Prime Numbers Between 1 and N

n = int(input("Enter number: "))

for num in range(2, n + 1):
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count = count + 1

    if count == 2:
        print(num)


# 14. Factorial Using Loop

n = int(input("Enter number: "))

fact = 1

for i in range(1, n + 1):
    fact = fact * i

print("Factorial =", fact)


# 15. Fibonacci Series

n = int(input("Enter number of terms: "))

a = 0
b = 1

for i in range(n):
    print(a)
    a, b = b, a + b

# 16. Armstrong Number

n = int(input("Enter number: "))

temp = n
total = 0
digits = len(str(n))

while temp > 0:
    digit = temp % 10
    total = total + digit ** digits
    temp = temp // 10

if total == n:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")

# 17. Reverse Number and Check Palindrome

n = int(input("Enter number: "))

temp = n
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp = temp // 10

print("Reverse =", reverse)

if n == reverse:
    print("Palindrome Number")
else:
    print("Not Palindrome")

# 18. Find GCD of Two Numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

while b != 0:
    a, b = b, a % b

print("GCD =", abs(a))

# 5. FUNCTIONS

# 19. String Palindrome Function

def palindrome(s):
    if s == s[::-1]:
        return True
    else:
        return False

print(palindrome("madam"))


# 20. Count Vowels and Consonants

def count_letters(s):
    vowels = 0
    consonants = 0

    for i in s.lower():
        if i.isalpha():
            if i in "aeiou":
                vowels = vowels + 1
            else:
                consonants = consonants + 1

    print("Vowels =", vowels)
    print("Consonants =", consonants)

count_letters("Hello World")


# 21. Simple and Compound Interest

def interest(p, r, t):
    si = (p * r * t) / 100
    ci = p * (1 + r / 100) ** t - p

    print("Simple Interest =", si)
    print("Compound Interest =", ci)

interest(1000, 5, 2)


# 22. Find All Factors of a Number

def factors(n):
    for i in range(1, n + 1):
        if n % i == 0:
            print(i)

factors(12)


# 23. Second Largest Number in a List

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

# 6. LISTS

# 24. Merge Two Lists Without Duplicates

a = [1, 2, 3, 4]
b = [3, 4, 5, 6]

result = []

for i in a + b:
    if i not in result:
        result.append(i)

print(result)


# 25. Second Largest and Second Smallest

numbers = [10, 20, 30, 40, 50]

unique = []

for i in numbers:
    if i not in unique:
        unique.append(i)

if len(unique) >= 2:
    smallest = unique[0]
    largest = unique[0]

    for i in unique:
        if i < smallest:
            smallest = i
        if i > largest:
            largest = i

    second_smallest = None
    second_largest = None

    for i in unique:
        if i > smallest:
            if second_smallest is None or i < second_smallest:
                second_smallest = i

        if i < largest:
            if second_largest is None or i > second_largest:
                second_largest = i

    print("Second Smallest =", second_smallest)
    print("Second Largest =", second_largest)
else:
    print("Not enough elements")


# 26. Rotate List to Left by K Positions

numbers = [1, 2, 3, 4, 5]

k = int(input("Enter rotation: "))

k = k % len(numbers)

result = numbers[k:] + numbers[:k]

print(result)


# 27. Separate Even and Odd Numbers

numbers = [1, 2, 3, 4, 5, 6]

even = []
odd = []

for i in numbers:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Even =", even)
print("Odd =", odd)


# 28. Common Elements Between Two Lists

a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]

common = []

for i in a:
    if i in b and i not in common:
        common.append(i)

print(common)

# 7. TUPLES AND SETS
# 29. Frequency of Each Element in Tuple

my_tuple = (1, 2, 2, 3, 3, 3, 4)

for i in set(my_tuple):
    print(i, "=", my_tuple.count(i))


# 30. Union, Intersection and Difference

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Union =", a.union(b))
print("Intersection =", a.intersection(b))
print("Difference =", a.difference(b))


# 31. Check Whether One Set is Subset of Another

a = {1, 2}
b = {1, 2, 3, 4, 5}

if a.issubset(b):
    print("A is Subset of B")
else:
    print("A is not Subset of B")

# 8. DICTIONARIES

# 32. Count Frequency of Words in Sentence

sentence = "python is easy and python is powerful"

words = sentence.split()

frequency = {}

for i in words:
    if i in frequency:
        frequency[i] = frequency[i] + 1
    else:
        frequency[i] = 1

print(frequency)


# 33. Create Dictionary from Two Lists

keys = ["Name", "Age", "City"]
values = ["Rahul", 20, "Nashik"]

result = dict(zip(keys, values))

print(result)


# 34. Sort Dictionary by Values

my_dict = {"A": 30, "B": 10, "C": 20}

result = dict(sorted(my_dict.items(), key=lambda x: x[1]))

print(result)

# 9. FILE HANDLING

# 35. Count Lines, Words and Characters

file = open("sample.txt", "r")

text = file.read()

lines = text.splitlines()
words = text.split()
characters = len(text)

print("Lines =", len(lines))
print("Words =", len(words))
print("Characters =", characters)

file.close()


# 36. Copy Even Numbered Lines to Another File

with open("sample.txt", "r") as file:
    lines = file.readlines()

with open("output.txt", "w") as file:
    for i in range(1, len(lines), 2):
        file.write(lines[i])

print("Even numbered lines copied")

# 10. EXCEPTION HANDLING

# 37. Handle Invalid Integer Input

try:
    n = int(input("Enter an integer: "))
    print("Number =", n)

except ValueError:
    print("Invalid Input! Please enter an integer.")


# 38. Handle File Not Found Error

try:
    file = open("sample.txt", "r")
    print(file.read())
    file.close()

except FileNotFoundError:
    print("File Not Found")

# 11. MODULES

# 39. Random Password Generator

import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(length):
        password = password + random.choice(characters)

    return password

print(generate_password(8))


# 40. Calculate Days Between Two Dates

from datetime import datetime

date1 = input("Enter first date (DD-MM-YYYY): ")
date2 = input("Enter second date (DD-MM-YYYY): ")

d1 = datetime.strptime(date1, "%d-%m-%Y")
d2 = datetime.strptime(date2, "%d-%m-%Y")

difference = abs((d2 - d1).days)

print("Number of Days =", difference)
