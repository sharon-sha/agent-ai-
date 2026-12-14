
from functions.write_file import write_file




# Test 1: Overwrite an existing file
print(write_file(
    "calculator",
    "lorem.txt",
    "wait, this isn't lorem ipsum"
))

# Test 2: Write to a file inside a new directory
print(write_file(
    "calculator",
    "pkg/morelorem.txt",
    "lorem ipsum dolor sit amet"
))

# Test 3: Attempt to write outside the working directory
print(write_file(
    "calculator",
    "/tmp/temp.txt",
    "this should not be allowed"
))
