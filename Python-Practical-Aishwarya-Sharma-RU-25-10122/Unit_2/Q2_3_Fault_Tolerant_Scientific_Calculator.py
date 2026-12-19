# Name: Aishwarya Sharma
# Roll Number: RU-25-10122
# Unit: 2
# Question Number: 2.3

import math

history = []


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


def calculate():
    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("1. Addition   2. Subtraction   3. Multiplication")
    print("4. Division   5. Power         6. Square root")
    print("7. Logarithm  8. Sine          9. Cosine")
    print("0. Back to menu")

    choice = input("Choose operation: ").strip()
    if choice == "0":
        return

    try:
        if choice in {"1", "2", "3", "4", "5"}:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            if choice == "1":
                result, expression = a + b, f"{a} + {b}"
            elif choice == "2":
                result, expression = a - b, f"{a} - {b}"
            elif choice == "3":
                result, expression = a * b, f"{a} * {b}"
            elif choice == "4":
                result, expression = a / b, f"{a} / {b}"
            else:
                result, expression = math.pow(a, b), f"{a} ** {b}"
        elif choice in {"6", "7", "8", "9"}:
            a = float(input("Enter a number: "))
            if choice == "6":
                if a < 0:
                    raise NegativeSqrtError("Cannot calculate square root of a negative number.")
                result, expression = math.sqrt(a), f"sqrt({a})"
            elif choice == "7":
                result, expression = math.log(a), f"log({a})"
            elif choice == "8":
                result, expression = math.sin(math.radians(a)), f"sin({a} degrees)"
            else:
                result, expression = math.cos(math.radians(a)), f"cos({a} degrees)"
        else:
            print("Invalid operation.")
            return

        print("Result:", result)
        history.append((expression, result))
    except ValueError as error:
        print("Value error:", error)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError:
        print("Error: Result is too large.")
    except NegativeSqrtError as error:
        print("Custom error:", error)
    except (TypeError,):
        print("Error: Invalid input type.")
    else:
        print("Calculation completed successfully.")
    finally:
        print("Audit status: calculation attempt recorded.")


def main():
    while True:
        print("\n1. Perform calculation")
        print("2. View valid calculation history")
        print("0. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            calculate()
        elif choice == "2":
            print("\n--- VALID CALCULATION HISTORY ---")
            if not history:
                print("No valid calculations yet.")
            for expression, result in history:
                print(f"{expression} = {result}")
        elif choice == "0":
            print("Calculator closed.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
