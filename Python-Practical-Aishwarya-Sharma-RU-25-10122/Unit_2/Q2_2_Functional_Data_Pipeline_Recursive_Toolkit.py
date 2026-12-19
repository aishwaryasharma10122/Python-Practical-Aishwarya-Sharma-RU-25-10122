# Name: Aishwarya Sharma
# Roll Number: RU-25-10122
# Unit: 2
# Question Number: 2.2

operation_count = 0


def track_operation():
    global operation_count
    operation_count += 1


def fibonacci(n):
    track_operation()
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    track_operation()
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(values):
    track_operation()
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])


def recursive_binary_search(values, target, low=0, high=None):
    track_operation()
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)


def greet(name="Student"):
    track_operation()
    return f"Hello, {name}!"


def describe_student(name, course):
    track_operation()
    return f"{name} is studying {course}."


def main():
    global operation_count
    while True:
        print("\n--- FUNCTIONAL DATA PIPELINE ---")
        print("1. Fibonacci")
        print("2. Factorial")
        print("3. Recursive list sum")
        print("4. Recursive binary search")
        print("5. Default/keyword arguments and scope")
        print("6. Lambda, filter and map pipeline")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            n = int(input("Enter number of terms (0-20): "))
            if 0 <= n <= 20:
                print([fibonacci(i) for i in range(n)])
            else:
                print("Enter a value from 0 to 20.")
        elif choice == "2":
            n = int(input("Enter a non-negative integer (0-900): "))
            if 0 <= n <= 900:
                print("Factorial:", factorial(n))
            else:
                print("Invalid input.")
        elif choice == "3":
            values = list(map(int, input("Enter integers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(values))
        elif choice == "4":
            values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
            target = int(input("Enter value to search: "))
            print("Index:", recursive_binary_search(values, target))
            print("(The list is sorted before searching.)")
        elif choice == "5":
            name = input("Enter name (blank for default): ").strip()
            print(greet(name) if name else greet())
            print(describe_student(course="Python", name="Aditya"))
            print("Global operation counter:", operation_count)
        elif choice == "6":
            values = list(map(float, input("Enter numbers separated by spaces: ").split()))
            cleaned = list(filter(lambda x: x >= 0, values))
            evens = list(filter(lambda x: x % 2 == 0, cleaned))
            transformed = list(map(lambda x: round((x * 0.90) ** 2, 2), evens))
            print("After removing negatives:", cleaned)
            print("Even values:", evens)
            print("Discounted then squared values:", transformed)
        elif choice == "0":
            print("Total operations executed:", operation_count)
            print("Exiting toolkit.")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
