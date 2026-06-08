def display_menu():
    print("\n===== Student Grade Calculator =====")
    print("1. Add a student")
    print("2. Add a subject & grade for a student")
    print("3. View all students")
    print("4. Calculate student average")
    print("5. Calculate class average")
    print("6. Find top student")
    print("7. Exit")

def add_student(students):
    name = input("Student name: ").strip()
    if name in students:
        print("Student already exists!")
        return
    students[name] = {}
    print(f"Student {name} added.")

def add_grade(students):
    if not students:
        print("No students yet. Add a student first.")
        return
    name = input("Student name: ").strip()
    if name not in students:
        print("Student not found.")
        return
    subject = input("Subject: ").strip()
    try:
        grade = float(input("Grade (0-100): "))
        if 0 <= grade <= 100:
            students[name][subject] = grade
            print(f"Added {subject}: {grade} for {name}.")
        else:
            print("Grade must be between 0 and 100.")
    except ValueError:
        print("Invalid number.")

def view_all(students):
    if not students:
        print("No students to display.")
        return
    print("\n" + "="*40)
    for name, grades in students.items():
        print(f"\nStudent: {name}")
        if not grades:
            print("  No grades yet.")
        else:
            for subject, grade in grades.items():
                print(f"  {subject}: {grade}")
    print("="*40)

def calculate_student_average(grades):
    if not grades:
        return 0
    total = sum(grades.values())
    return total / len(grades)

def show_student_average(students):
    if not students:
        print("No students.")
        return
    name = input("Student name: ").strip()
    if name not in students:
        print("Not found.")
        return
    grades = students[name]
    if not grades:
        print("No grades for this student.")
        return
    avg = calculate_student_average(grades)
    print(f"{name}'s average: {avg:.2f}")

def show_class_average(students):
    if not students:
        print("No students.")
        return
    total_avg = 0
    count = 0
    for grades in students.values():
        if grades:
            total_avg += calculate_student_average(grades)
            count += 1
    if count == 0:
        print("No grades recorded.")
    else:
        class_avg = total_avg / count
        print(f"Class average (across {count} students with grades): {class_avg:.2f}")

def show_top_student(students):
    if not students:
        print("No students.")
        return
    best_name = None
    best_avg = -1
    for name, grades in students.items():
        if not grades:
            continue
        avg = calculate_student_average(grades)
        if avg > best_avg:
            best_avg = avg
            best_name = name
    if best_name is None:
        print("No student has any grades.")
    else:
        print(f"Top student: {best_name} with average {best_avg:.2f}")

def main():
    students = {}
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            add_student(students)
        elif choice == "2":
            add_grade(students)
        elif choice == "3":
            view_all(students)
        elif choice == "4":
            show_student_average(students)
        elif choice == "5":
            show_class_average(students)
        elif choice == "6":
            show_top_student(students)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()