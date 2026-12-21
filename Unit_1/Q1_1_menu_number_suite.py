# Name: Naitik Raj
# ERP / Roll Number: RU-25-10862
# Unit: 1
# Question: 1.1

import math

while True:
    print("\n1. Prime factors and prime check")
    print("2. Armstrong and palindrome")
    print("3. GCD and LCM")
    print("4. Numeric pyramid")
    print("5. Future option")
    print("0. Exit")
    choice = input("Enter choice: ").strip()

    if not choice.isdigit():
        print("Invalid choice. Try again.")
        continue
    choice = int(choice)

    if choice == 0:
        break
    elif choice == 1:
        n = int(input("Enter a positive integer: "))
        if n < 2:
            print("Prime: No")
        else:
            prime = True
            for i in range(2, int(math.sqrt(n)) + 1):
                if n % i == 0:
                    prime = False
                    break
            print("Prime:", "Yes" if prime else "No")
        factors, x, d = [], n, 2
        while x > 1:
            if x % d == 0:
                factors.append(d)
                x //= d
            else:
                d += 1
        print("Prime factors:", factors)
    elif choice == 2:
        n = int(input("Enter a non-negative integer: "))
        s = str(n)
        print("Palindrome:", s == s[::-1])
        print("Armstrong:", n == sum(int(ch) ** len(s) for ch in s))
    elif choice == 3:
        a, b = int(input("Enter first number: ")), int(input("Enter second number: "))
        g = math.gcd(a, b)
        print("GCD:", g)
        print("LCM:", abs(a * b) // g if g else 0)
    elif choice == 4:
        rows = int(input("Number of rows: "))
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()
    elif choice == 5:
        pass
        print("This option is reserved for future use.")
    else:
        print("Choose a number from 0 to 5.")
