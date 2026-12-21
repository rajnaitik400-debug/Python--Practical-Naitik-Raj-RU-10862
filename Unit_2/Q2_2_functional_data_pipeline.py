# Name: Naitik Raj
# ERP / Roll Number: RU-25-10862
# Unit: 2
# Question: 2.2

operations = 0

def fib(n):
    return n if n <= 1 else fib(n-1) + fib(n-2)

def factorial(n):
    return 1 if n <= 1 else n * factorial(n-1)

def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    return "Hello " + name

def add(a, b=0):
    global operations
    operations += 1
    return a + b

print("1. Fibonacci  2. Factorial  3. Recursive list sum")
print("4. Binary search  5. Functional pipeline  6. Scope/default/keyword demo")
choice = input("Choose: ").strip()
if choice == "1":
    n = int(input("n: "))
    print([fib(i) for i in range(n)])
elif choice == "2":
    print("Factorial:", factorial(int(input("n: "))))
elif choice == "3":
    nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
    print("Sum:", recursive_sum(nums))
elif choice == "4":
    nums = sorted(map(int, input("Enter numbers separated by spaces: ").split()))
    target = int(input("Target: "))
    print("Sorted list:", nums, "Index:", binary_search(nums, target))
elif choice == "5":
    nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
    clean = list(filter(lambda x: x >= 0, nums))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    print("Non-negative:", clean)
    print("Evens:", evens)
    print("Squared after 10% discount:", list(map(lambda x: round((x * .9) ** 2, 2), evens)))
elif choice == "6":
    print(greet())
    print(greet(name=input("Name: ")))
    print("Addition:", add(a=5, b=3))
    print("Operations:", operations)
else:
    print("Invalid choice")
