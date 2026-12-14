from functions.get_file_content import get_file_content

# Test 1: Large file truncation
result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")

# Test 2: Read main.py
print(get_file_content("calculator", "main.py"))

# Test 3: Read calculator.py
print(get_file_content("calculator", "pkg/calculator.py"))

# Test 4: Attempt to read outside working directory
print(get_file_content("calculator", "/bin/cat"))

# Test 5: Attempt to read nonexistent file
print(get_file_content("calculator", "pkg/does_not_exist.py"))
