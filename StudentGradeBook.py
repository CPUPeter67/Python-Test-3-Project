five_pairs = {"Micheal": 95, "Hannah": 87, "Daniel": 42, "Josephine": 100, "Ethan": 78}

# Finding the average of all the students using the 'for loop'.

total = 0
count = 0
for grade in five_pairs.values():
    total += grade
    count += 1
average = total / count if count > 0 else 0
print(f"The average grade of this set of students is: {average}")

five_pairs.get("Micheal")
if five_pairs.get("Micheal") is None:
    print("Micheal is missing from the book!")

five_pairs.get("Hannah")
if five_pairs.get("Hannah") is None:
    print("Hannah is missing from the book!")

five_pairs.get("Daniel")
five_pairs.get("Daniel")
if five_pairs.get("Daniel") is None:
    print("Daniel is missing from the book!")

five_pairs.get("Josephine")
if five_pairs.get("Josephine") is None:
    print("Josephine is missing from the book!")

five_pairs.get("Ethan")
if five_pairs.get("Ethan") is None:
    print("Ethan is missing from the book!")

student_name = input("Please enter a student: ")
if student_name == "Micheal":
    five_pairs.get("Micheal")
    print(f"Micheal's grade is: {five_pairs.get('Micheal')}")
if student_name == "Hannah":
    five_pairs.get("Hannah")
    print(f"Hannah's grade is: {five_pairs.get('Hannah')}")
if student_name == "Daniel":
    five_pairs.get("Daniel")
    print(f"Daniel's grade is: {five_pairs.get('Daniel')}")
if student_name == "Josephine":
    five_pairs.get("Josephine")
    print(f"Josephine's grade is: {five_pairs.get('Josephine')}")
if student_name == "Ethan":
    five_pairs.get("Ethan")
    print(f"Ethan's grade is: {five_pairs.get('Ethan')}")


min(five_pairs.values())
max(five_pairs.values())

print(f"The highest grade in this set of students is: {max(five_pairs.values())}")
print(f"The lowest grade in this set of students is: {min(five_pairs.values())}")

