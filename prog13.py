sub_1 = float (input("Enter marks for the 1st subject: "))
sub_2 = float (input("Enter marks for the 2nd subject: "))
sub_3 = float (input("Enter marks for the 3rd subject: "))
sub_4 = float (input("Enter marks for the 4th subject: "))
sub_5 = float (input("Enter marks for the 5th subject: "))
def func():
    total = sub_1+sub_2+sub_3+sub_4+sub_5
    print(" The Total marks is: ",total)
    per = (total/250)*100
    print(" The percentage marks is: ",per)
    if(per>=90):
        print("Grade O")
    elif(per>=80):
        print("Grade A+")
    elif(per>=70):
        print("Grade A")
    elif(per>=65):
        print("Grade B+")
    elif(per>=60):
        print("Grade B")
    elif(per>=55):
        print("Grade C")
    elif(per>=50):
        print("Grade D")
    elif(per>=45):
        print("Grade E")
    elif(per<=40):
        print("Grade F")
    else:
        print("Invalid Input!")
func()
