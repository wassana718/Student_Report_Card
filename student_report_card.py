# Student Report card system
def calculate_avg(marks):
    total = 0 
    for score in marks.values():
        total += score
    return total / len (marks)

def get_grade(avg):
    if avg >= 80:
        return "Grade: A"
    elif avg >= 60:
        return "Grade: B"
    elif avg >= 40:
        return "Grade: c"
    else:
        return "Fail"
    
def display_report(student):
    print("\n--- REPORT CARD ---")
    print("Name:", student["name"])
    print("Roll:", student["roll"])
    print("Marks:")

    for subject, mark in student["marks"].items():
        print(subject, ":", mark)
    
    print("Average:", student["average"])
    print("Grade:", student["grade"])
    print("----------------")

students = [] # list to store all students

while True:
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    subjects = ["Math", "Science", "English", "Computer", "Social"]
    marks = {}

    for subject in subjects:
        while True:
            try:
                score = float(input(f"Enter marks for {subject}: "))
                marks[subject] = score
                break
            except:
                print("Please enter number only!")

    avg = calculate_avg(marks)
    grade = get_grade(avg)
    
    student = {
        "name": name,
        "roll": roll,
        "marks": marks,
        "average": avg,
        "grade": grade
    }

    students.append(student)
    display_report(student)

    # save to file 
    filename = roll + "_report.txt"   
    try:
        file = open(filename, "w")
        file.write("---REPORT CARD ---\n")

        file.write("Name: "+ name + "\n")
        file.write("Roll: " + roll + "\n")

        for subject, mark in marks.items():
            file.write(subject + ":" + str(mark) + "\n")

        file.write("Average: " + str(avg) + "\n")
        file.write("Grade: " + grade + "\n")
        file.close()

        print("Report saved in file: ", filename)

    except:
        print("Error saving file!")

    choice = input("Add another student? (y\n): ")
    if choice != "y":
        break

print("\nProgram finished.")