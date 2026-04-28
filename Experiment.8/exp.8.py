# Example list
numbers = [10, 20, 30]

# Division operation
try:
    a = int(input("Enter a numerator: "))
    b = int(input("Enter a denominator: "))
    result = a / b
    print("Division result:", result)

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

except ValueError:
    print("Error: Invalid input. Please enter an integer.")

# List access operation
try:
    print("\nList:", numbers)
    index = int(input("Enter index to access in the list [0,1,2]: "))
    print("Element at index", index, "is", numbers[index])

except IndexError:
    print("Error: Index out of range for the list.")

except ValueError:
    print("Error: Invalid input. Please enter an integer.")

finally:
    print("\nProgram execution completed.")