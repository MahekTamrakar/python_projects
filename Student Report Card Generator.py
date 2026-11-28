def get_student_data():
    ask = int(input("how many student data u want to enter?: "))
    student_data = []
    for i in range(0,ask):
        name = input("enter student name:")
        rno = int(input("enter student roll no:"))
        sub = ("english","hindi","Maths","Science","SST")
        student_marks = {}
        for i in sub:
            marks = int(input(f"enter {i} marks:"))
            student_marks[i]=marks
        data_dict = {"name":name,"roll_no":rno,"marks":student_marks}
        student_data.append(data_dict)
        print()
    print("data inserted successfully")
    return student_data

def display_all_data(s):
    for i in s:
        print(i)

def calculate_result(student_marks):
    total = 0
    for i in student_marks.values():
        total = total +i
    per = total/5
    if per >=90 and per<=100:
        g="Grade A+"
    elif per >=80 and per<=89:
        g="Grade A"
    elif per >=70 and per<=79:
        g="Grade B"
    elif per >=60 and per<=69:
        g="Grade C"
    elif per >=40 and per<=59:
        g="Grade D "
    elif per >=0 and per<=39:
        g="Fail"
    else:
        g="invalid marks"
    res_data = {"total marks":total,"percentage":per,"grade":g}
    return res_data

def display_report_card(specific,s):
    print("REPORT CARD")
    found = False
    for i in s:
        if specific == i["roll_no"]:
            found=True
            res = calculate_result(i["marks"])
            print("\n----- REPORT CARD -----")
            print("Student Name:", i["name"])
            print("Roll Number:", i["roll_no"])
            print("Total Marks:", res["total marks"])
            print("Percentage:", res["percentage"], "%")
            print("Grade:", res["grade"])
            break
    if not found:
        print("student not found")

def main():
    print("STUDENT REPORT CARD GENERATOR")
    print()
    s=get_student_data()
    print()
    display_all_data(s)
    print()
    for i in s:
        res = calculate_result(i["marks"])
        print("roll no:",i["roll_no"],res)
    print()
    specific = int(input("enter roll no whose report card u want:"))
    display_report_card(specific,s)
main()