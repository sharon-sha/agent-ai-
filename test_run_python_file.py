
from functions.run_python_file import run_python_file

# Test 1: Run calculator without arguments
print("Test 1:")
print(run_python_file("calculator", "main.py"))

# Test 2: Run calculator with an expression
print("\nTest 2:")
print(run_python_file("calculator", "main.py", ["3 + 5"]))

# Test 3: Run calculator tests
print("\nTest 3:")
print(run_python_file("calculator", "tests.py"))

# Test 4: Attempt to execute outside working directory
print("\nTest 4:")
print(run_python_file("calculator", "../main.py"))

# Test 5: Attempt to execute nonexistent file
print("\nTest 5:")
print(run_python_file("calculator", "nonexistent.py"))

# Test 6: Attempt to execute a non-Python file
print("\nTest 6:")
print(run_python_file("calculator", "lorem.txt"))
