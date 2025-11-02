file_name = input("Enter the file name: ")
which_lines = int(input("How many lines from the end do you want to display: "))
file = open(file_name)

lines = []

for line in file:
    lines.append(line.rstrip())

file.close()

print(f"\nLast {which_lines} line(s) of the file: ")
total_lines = len(lines)

start_index = max(0, total_lines - which_lines)

for i in range(start_index, total_lines):
    print(lines[i])
