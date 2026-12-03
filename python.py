 for i in range(1, 11):

    name = input("Enter student name: ")
    marks = int(input("Enter student marks: "))

    if marks >= 90:
        grade = "Grade A - Excellent!"
        scholarship = 10000

    elif marks >= 80:
        grade = "Grade B - Very Good!"
        scholarship = 5000

    elif marks >= 50:
        grade = "Grade C - Passed!"
        scholarship = 0

    else:
        grade = "Failed!"
        scholarship = 0

    print("\n----- Student Result -----")
    print("Name:", name)
    print("Grade:", grade)
    print("Scholarship: Rs.", scholarship)
    print("--------------------------")