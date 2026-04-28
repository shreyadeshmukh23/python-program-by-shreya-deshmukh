# Step 1: Create and write to a file
file_name = "course_outcomes.txt"

with open(file_name, "w") as file:
    file.write("Course Outcomes (COs):\n")
    file.write("1. Understand the basics of Python programming.\n")
    file.write("2. Apply loops, functions, and data structures.\n")
    file.write("3. Handle files and perform basic I/O operations.\n")
    file.write("4. Solve programming problems using logic and algorithms.\n")
    file.write("5. Develop small projects using Python.\n")

print(f"Data written to {file_name} successfully.\n")

# Step 2: Read the file content
print("Reading file content:")
with open(file_name, "r") as file:
    print(file.read())

# Step 3: Append a new course outcome
with open(file_name, "a") as file:
    file.write("6. Gain understanding of basic software development practices.\n")

print("After appending a new course outcome:")

with open(file_name, "r") as file:
    print(file.read())

# Step 4: Count number of course outcomes (excluding heading)
with open(file_name, "r") as file:
    lines = file.readlines()

count = sum(1 for line in lines if line.strip() and line[0].isdigit())

print("Number of course outcomes:", count)