def get_grade(percentage):
    """Returns the letter grade based on the percentage score."""
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

def main():
    print("=== STUDENT GRADE CALCULATOR ===")
    
    # Get and validate the number of subjects
    try:
        num_subjects = int(input("Enter the number of subjects: "))
        if num_subjects <= 0:
            print("Error: Number of subjects must be greater than 0.")
            return
    except ValueError:
        print("Error: Please enter a valid integer for the number of subjects.")
        return

    total_marks = 0
    
    # Loop through each subject to collect marks
    for i in range(1, num_subjects + 1):
        while True:
            try:
                mark = float(input(f"Enter marks for Subject {i} (0-100): "))
                if 0 <= mark <= 100:
                    total_marks += mark
                    break
                else:
                    print("Invalid input! Marks must be between 0 and 100.")
            except ValueError:
                print("Invalid input! Please enter a numerical value.")

    # Calculate average percentage and determine grade
    percentage = total_marks / num_subjects
    grade = get_grade(percentage)

    # Display results
    print("\n--- PERFORMANCE SUMMARY ---")
    print(f"Total Marks Scored: {total_marks:.2f} / {num_subjects * 100}")
    print(f"Average Percentage: {percentage:.2f}%")
    print(f"Final Letter Grade: {grade}")

if __name__ == "__main__":
    main()
