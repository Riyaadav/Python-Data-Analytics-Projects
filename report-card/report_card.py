#report card  

maths = int(input("Enter Maths marks: "))
science = int(input("Enter Science marks: "))
english = int(input("Enter English marks: "))

total = maths + science + english
percentage = total / 3

print("\n----REPORT CARD----")
print("Total Marks: ", total)
print("Percentage: ", round(percentage, 2))


if percentage > 100:
    print("Enter correct Grade")
elif percentage >= 90:
    print("Grade: A+")
elif percentage >= 80:
    print("Grade: A")
elif percentage >= 70:
    print("Grade: B")
elif percentage >= 60:
    print("Grade: C")
elif percentage >= 40:
    print("Grade: D")
else:
    print("Grade: F, Need improvement")