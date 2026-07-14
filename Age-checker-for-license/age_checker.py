#Age check for driving

Age = int(input("Enter your Age:"))

if Age < 16:
    print("Too young to drive any vehicle.")

elif Age >= 16 and Age < 18:
    print("Eligible for a two-wheeler license.")

elif Age >= 18 and Age < 60:
    print("Eligible for all standar driving licenses.")

else:
    print("Not Eligible")