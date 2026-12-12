marks=int(input("Enter your marks"))
if (marks>=0 or marks<100):
    if(marks>=0 and marks<40):
        print("the grade would be:","Fail")
    elif(marks>=40 and marks<=50):
        print("the grade would be:","C")
    elif(marks>50 and marks<=60):
        print("the grade would be:","B")
    elif(marks>60 and marks<=75):
        print("the grade would be:","A")
    elif(marks>75 and marks<=95):
            print("the grade would be:","A+")
    elif(marks>96):
            print("the grade would be:","Outstanding")
else:
     print("invalid marks entered")
    