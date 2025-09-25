# Student Score Analyzer

def calculate_grade(score):
    """Return grade based on score"""
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"

def student_score_analyzer():
    students = {}
    n = int(input("Enter number of students: "))

    # Collect data
    for i in range(n):
        name = input(f"\nEnter name of student {i+1}: ")
        score = float(input(f"Enter score of {name}: "))
        students[name] = score

    print("\n--- Student Report ---")
    for name, score in students.items():
        grade = calculate_grade(score)
        print(f"{name} - Score: {score} | Grade: {grade}")

    # Analysis
    scores = list(students.values())
    avg_score = sum(scores) / len(scores)
    highest = max(students, key=students.get)
    lowest = min(students, key=students.get)

    print("\n--- Class Analysis ---")
    print(f"Average Score: {avg_score:.2f}")
    print(f"Highest Score: {students[highest]} ({highest})")
    print(f"Lowest Score: {students[lowest]} ({lowest})")

# Run the analyzer
student_score_analyzer()
