# Name: Naitik Raj
# ERP / Roll Number: RU-25-10862
# Unit: 2
# Question: 2.3

import math

class NegativeSqrtError(Exception):
    pass

history = []
while True:
    print("\\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Power 6.Sqrt 7.Log 8.Sin 9.Show history 0.Exit")
    choice = input("Choice: ").strip()
    if choice == "0":
        break
    try:
        if choice == "9":
            print(history)
            continue
        if choice not in [str(i) for i in range(1, 9)]:
            raise ValueError("Choose 0 to 9")
        a = float(input("Enter number: "))
        if choice in ("1", "2", "3", "4", "5"):
            b = float(input("Enter second number: "))
        if choice == "1": result = a + b
        elif choice == "2": result = a - b
        elif choice == "3": result = a * b
        elif choice == "4": result = a / b
        elif choice == "5": result = a ** b
        elif choice == "6":
            if a < 0: raise NegativeSqrtError("Square root of a negative number is not real")
            result = math.sqrt(a)
        elif choice == "7": result = math.log(a)
        else: result = math.sin(math.radians(a))
    except ZeroDivisionError:
        print("Error: division by zero")
    except NegativeSqrtError as e:
        print("Error:", e)
    except ValueError as e:
        print("Input error:", e)
    except OverflowError:
        print("Error: result is too large")
    else:
        history.append((choice, result))
        print("Result:", result)
    finally:
        print("Audit: calculation attempt completed")
print("Valid calculation history:", history)
