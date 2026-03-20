name = input("Enter student name: ")
math = float(input("Enter Math grade: "))
phys = float(input("Enter Physics grade: "))
py = float(input("Enter Python grade: "))

avg = (math + phys + py) / 3
gpa = avg / 25
money = 35000 if avg >= 90 else 0

print("==============================")
print("STUDENT REPORT CARD")
print("==============================")
print("Student     :", name)
print("Math        :", math)
print("Physics     :", phys)
print("Python      :", py)
print("------------------------------")
print("Average     :", round(avg, 2))
print("GPA         :", round(gpa, 2))
print("Scholarship :", money, "KZT")
print("==============================")

print("Scholarship granted:", avg >= 90)
print("Perfect score:", avg == 100)