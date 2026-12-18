print("=== Grade Average Calculator ===")

grades = []

while True:
    entry = input("Enter grade (0-100) or type 'done' to finish: ")

    if entry.strip().lower() == "done":
        break

    try:
        grade = float(entry)
        if 0 <= grade <= 100:
            grades.append(grade)
        else:
            print("Warning: Please enter a grade between 0 and 100.")
    except ValueError:
        print("Warning: Enter a valid number or 'done'.")

if grades:
    avg = sum(grades) / len(grades)
    print("\n--- Final Result ---")
    print(f"Total Grades: {len(grades)}")
    print(f"Highest Grade: {max(grades)}")
    print(f"Lowest Grade: {min(grades)}")
    print(f"Average: {avg:.2f}")

    if avg >= 90:
        print("Overall Standing: Excellent")
    elif avg >= 80:
        print("Overall Standing: Very Good")
    elif avg >= 70:
        print("Overall Standing: Good")
    elif avg >= 60:
        print("Overall Standing: Pass")
    else:
        print("Overall Standing: Needs Improvement")
else:
    print("\nNo grades were entered.")