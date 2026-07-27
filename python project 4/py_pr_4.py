marks = []

n = int(input("Enter number of students: "))

while n < 1:
    n = int(input("Please enter a valid number of students: "))

for i in range(n):
    while True:
        try:
            score = int(input(f"Enter marks for student {i + 1}: "))
            if 0 <= score <= 100:
                marks.append(score)
                break
            else:
                print("Marks must be between 0 and 100. Try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")

total_students = len(marks)
highest = max(marks)
lowest = min(marks)
average = sum(marks) / total_students

passed_list = [m for m in marks if m >= 40]
failed_list = [m for m in marks if m < 40]
passed_count = len(passed_list)
failed_count = len(failed_list)

perfect_scores = marks.count(100)

pass_percentage = (passed_count / total_students) * 100

ascending = sorted(marks)
descending = sorted(marks, reverse=True)

unique_sorted_desc = sorted(set(marks), reverse=True)
unique_sorted_asc = sorted(set(marks))

second_highest = unique_sorted_desc[1] if len(unique_sorted_desc) > 1 else None
second_lowest = unique_sorted_asc[1] if len(unique_sorted_asc) > 1 else None

all_passed = all(m >= 40 for m in marks)
any_failed = any(m < 40 for m in marks)

grade_A = [m for m in marks if m >= 90]
grade_B = [m for m in marks if 80 <= m <= 89]
grade_C = [m for m in marks if 70 <= m <= 79]
grade_D = [m for m in marks if 60 <= m <= 69]
grade_E = [m for m in marks if 40 <= m <= 59]
grade_F = [m for m in marks if m < 40]

print("=" * 40)
print("        EXAM SCORE ANALYSIS REPORT")
print("=" * 40)

print(f"Total Students: {total_students}")
print(f"Highest Marks: {highest}")
print(f"Lowest Marks: {lowest}")
print(f"Average Marks: {average:.1f}")
print(f"Passed: {passed_count}")
print(f"Failed: {failed_count}")
print(f"Students Scored Exactly 100: {perfect_scores}")
print(f"Pass Percentage: {pass_percentage:.1f}%")

print("-" * 40)
print(f"Sorted Marks (Ascending): {ascending}")
print(f"Sorted Marks (Descending): {descending}")
print(f"Second Highest Marks: {second_highest}")
print(f"Second Lowest Marks: {second_lowest}")
print(f"All Students Passed: {all_passed}")
print(f"Any Student Failed: {any_failed}")

print("-" * 40)
print("Grade Distribution:")
print(f"  Grade A : {len(grade_A)} Students -> {grade_A}")
print(f"  Grade B : {len(grade_B)} Students -> {grade_B}")
print(f"  Grade C : {len(grade_C)} Students -> {grade_C}")
print(f"  Grade D : {len(grade_D)} Students -> {grade_D}")
print(f"  Grade E : {len(grade_E)} Students -> {grade_E}")
print(f"  Grade F : {len(grade_F)} Students -> {grade_F}")

print("=" * 40)

user_mark = input("Enter a mark to check if it exists in the list: ")
try:
    user_mark = int(user_mark)
    if user_mark in marks:
        print(f"{user_mark} exists in the marks list.")
    else:
        print(f"{user_mark} does NOT exist in the marks list.")
except ValueError:
    print("Skipped: no valid number entered.")
