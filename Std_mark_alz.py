import numpy as np

# Step 1: Input
num_students = int(input("Enter number of students: "))
num_subjects = int(input("Enter number of subjects: "))

students = []
for i in range(num_students):
    name = input(f"Enter name of student {i+1}: ")
    students.append(name)

subjects = []
for j in range(num_subjects):
    sub = input(f"Enter name of subject {j+1}: ")
    subjects.append(sub)

# Initialize marks array
marks = np.zeros((num_students, num_subjects))

# Input marks
for i in range(num_students):
    print(f"\nEnter marks for {students[i]}:")
    for j in range(num_subjects):
        marks[i][j] = float(input(f"{subjects[j]}: "))

# Step 2: Analysis
avg_student = marks.mean(axis=1)
avg_subject = marks.mean(axis=0)

# Step 3: Results
print("\n=== Student Averages ===")
for i, name in enumerate(students):
    print(f"{name}: {avg_student[i]:.2f}")

print("\n=== Subject Averages ===")
for j, sub in enumerate(subjects):
    print(f"{sub}: {avg_subject[j]:.2f}")

# Topper
topper_index = np.argmax(avg_student)
print(f"\n🏆 Topper: {students[topper_index]} ({avg_student[topper_index]:.2f})")

# Weakest subject
weakest_index = np.argmin(avg_subject)
print(f"📉 Weakest Subject: {subjects[weakest_index]} ({avg_subject[weakest_index]:.2f})")

# Most consistent student
std_devs = marks.std(axis=1)
consistent_index = np.argmin(std_devs)
print(f"📊 Most Consistent Student: {students[consistent_index]} (Std Dev = {std_devs[consistent_index]:.2f})")
