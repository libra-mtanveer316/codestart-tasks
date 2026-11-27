
# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 04: Lists and Tuples (Session 04)
# ============================================================
#
#  Name            : Muhammad Tanveer
#  GitHub username : libra-mtanveer316
#  Date            : 27 November 2026
#
#  (File name: muhammad_tanveer_task_04.py)
# ============================================================


# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# 1) My prediction: [3, 1, 2, 5]
print("--- Ex1 (1) ---")
nums = [3, 1, 2]
nums.append(5)
print(nums)

# 2) My prediction: [20, 30]  (index 1 up to, not including, 3)
print("--- Ex1 (2) ---")
print([10, 20, 30, 40][1:3])

# 3) My prediction: [1, 2, 3]  (b = a does not copy, both names point to the same list)
print("--- Ex1 (3) ---")
a = [1, 2]
b = a
b.append(3)
print(a)

# 4) My prediction: None  (sort() changes the list but returns None)
print("--- Ex1 (4) ---")
x = [5, 2, 8]
print(x.sort())

# 5) My prediction: <class 'tuple'>  (the comma makes it a tuple)
print("--- Ex1 (5) ---")
t = (5,)
print(type(t))

# 6) My prediction: 2  (the outer list has 2 items, each is a list)
print("--- Ex1 (6) ---")
print(len([[1, 2], [3, 4]]))


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
print("--- Ex2 fixed program ---")
marks = [72, 95, 64]
marks.extend([88, 50])          # Bug 1: append() takes only one item, extend() adds several
print("Last:", marks[-1])       # Bug 2: marks[5] is out of range (indexes are 0 to 4), -1 gives the last item

best = sorted(marks)            # Bug 3: sort() returns None, sorted() gives a new sorted list
print("Sorted:", best)

point = [3, 4]                  # Bug 4: tuples can't be changed, so I made it a list
point[0] = 5
print("Point:", point)


# ------------------------------------------------------------
# Exercise 3: To-do list manager
# ------------------------------------------------------------
tasks = []

while True:
    print("1) Add  2) Remove  3) Show  4) Quit")
    choice = input("Choose: ")

    if choice == "1":
        task = input("Task: ")
        tasks.append(task)
    elif choice == "2":
        task = input("Task to remove: ")
        if task in tasks:
            tasks.remove(task)
            print("Removed.")
        else:
            print("That task is not in the list.")
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks yet.")
        else:
            for i in range(len(tasks)):
                print(str(i + 1) + ".", tasks[i])
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Please choose 1, 2, 3 or 4.")


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: List explorer
# ------------------------------------------------------------
text = input("Enter 5 numbers: ")
numbers = []
for item in text.split():
    numbers.append(int(item))

print("Sorted  :", sorted(numbers))
print("Sum     :", sum(numbers))
print("Average :", sum(numbers) / len(numbers))
print("Largest :", max(numbers))
print("Smallest:", min(numbers))


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# 1) My prediction: [1, 2, 3, 1, 2, 3]  (* repeats the list)
print("--- Task2 (1) ---")
print([1, 2, 3] * 2)

# 2) My prediction: [4, 9, 7, 1]  (9 goes in at position 1)
print("--- Task2 (2) ---")
x = [4, 7, 1]
x.insert(1, 9)
print(x)

# 3) My prediction: [1, 2, 3]  (remove() deletes only the first 2)
print("--- Task2 (3) ---")
y = [1, 2, 2, 3]
y.remove(2)
print(y)

# 4) My prediction: [3, 2, 1]
print("--- Task2 (4) ---")
print(sorted([3, 1, 2], reverse=True))

# 5) My prediction: 2  (unpacking: a=1, b=2, c=3)
print("--- Task2 (5) ---")
a, b, c = (1, 2, 3)
print(b)

# 6) My prediction: Code Start
print("--- Task2 (6) ---")
print(" ".join(["Code", "Start"]))


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
print("--- Task3 fixed program ---")
names = ["ali", "sara", "omar"]
names.append("zara")                    # Bug 1: lists have no add(), the method is append()

for i in range(len(names)):             # Bug 2: len(names) + 1 goes one step too far and gives an IndexError
    print(names[i].title())

names.remove("sara")                    # Bug 3: the list holds "sara" in lowercase, "Sara" is not found
print("Total:", len(names))             # Bug 4: the closing bracket ) was missing


# ------------------------------------------------------------
# Task 4: Remove duplicates (without sets)
# ------------------------------------------------------------
numbers = [3, 7, 3, 9, 7, 1, 3]
unique = []

for n in numbers:
    if n not in unique:
        unique.append(n)

print(unique)


# ------------------------------------------------------------
# Task 5: Your field  (Option A: Codons)
# ------------------------------------------------------------
dna = input("Enter a DNA sequence: ").upper()
codons = []

# only full groups of 3 letters are used
for i in range(0, len(dna) - len(dna) % 3, 3):
    codons.append(dna[i:i + 3])

print(codons, "->", len(codons), "codons")
