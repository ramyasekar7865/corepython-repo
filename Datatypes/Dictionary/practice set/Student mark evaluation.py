def calculate_average(marks):
    total_marks=sum(marks.values())
    number_of_subjects=len(marks)
    average=total_marks/number_of_subjects
    return average
def evaluate_grade(average):
    if average>=90:
        return 'A'
    elif 80<=average<90:
        return 'B'
    elif 70<=average<80:
        return 'C'
    elif 60<=average<70:
        return 'D'
    else:
        return 'F'
def enter_student_data():
    student_name=input("Enter Student Name:")
    subject_marks={}
    for i in range(5):
        subject_name=input(f"Enter Name for subject{i+1}:")
        marks=float(input(f"Enter {subject_name} marks:"))
        subject_marks[subject_name]=marks
    return{'name':student_name,'marks':subject_marks}
def main():
    class_data=[]
    num_students=int(input("Enter the number of students in the class:"))
    
    for i in range(num_students):
        student_data=enter_student_data()
        class_data.append(student_data)
    class_total_marks=0
    
    for student in class_data:
        average_marks=calculate_average(student['marks'])
        grade=evaluate_grade(average_marks)
        
        print(f"\nStudent:{student['name']}")
        print("Subject-wise Marks:")
        for subject,marks in student['marks'].items():
            print(f"{subject}:{marks}")
        print("Overall Average:",average_marks)
        print("Grade:",grade)
        print("\n--------------")
    
        class_total_marks+=average_marks
    class_average=class_total_marks/num_students
    print("\n Class Average:", class_average)

if __name__=="__main__":
    main()