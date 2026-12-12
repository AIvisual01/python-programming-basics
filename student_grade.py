marks = []
for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i} (out of 100): "))
    marks.append(mark)
 
total = sum(marks)
percentage = total / 5
 
if percentage >= 90:
    grade = "A"
elif percentage >= 75:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "Fail"
 
print("Total marks:", total, "/ 500")
print(f"Percentage: {percentage:.2f}%")
print("Grade:", grade)
