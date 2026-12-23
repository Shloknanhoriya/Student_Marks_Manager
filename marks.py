students={}
n= int(input("Enter number of Students: "))
for i in range(n):
	name=input("Enter Student name: ")
	marks=float(input("Enter marks: "))
	students[name]=marks
for name, marks in students.item():
	print(name, marks)
if students:
	avg=sum(students.value())/len(students)
	print(f"Class Average: {avg:.2f}")
else:
	print("No students Added")
