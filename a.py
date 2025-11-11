Medical_Cause=(input("Do you have a medical cause ? Yes or No "))
Attendance=int(input("Enter your attendance : "))

if Medical_Cause == "Yes":
    print("You are allowed")
else:
    if Attendance>=75:
        print("You are allowed") 
    else:
        print("You are not allowed")
