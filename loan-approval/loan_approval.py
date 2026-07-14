#Loan approval

name = input("Enter your name: ")
age = int(input("Age: "))
income = int(input("Monthly Income: "))
credit_score = int(input("Credit Score: "))
employment = input("Enployment Status (yes/no): ")

if age < 18:
    print("Not Eligible")

elif employment != "yes":
    print("Loan Rejected (Applicant must be employed)")

elif income >= 60000 and credit_score >= 750:
    print("Loan Approved")
    print("You qualify for Premium Loan.")

elif income >= 40000 and credit_score >= 700:
    print("Loan Approved")
    print("You qualify for Standard Loan.")

elif income >= 25000 and credit_score >= 650:
    print("Loan Approved")
    print("You qualify for Basic Loan.")

else:
    print("Loan Rejected.")