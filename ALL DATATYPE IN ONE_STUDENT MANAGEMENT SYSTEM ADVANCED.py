#------------ITS JUST A PRACTICE PROJECT FOR PYTHON ON STUDENT MANAGEMENT SYSTEM-----------------

students=[("SOBHON", 71, 19, 8.2), ("SOUMYA", 72, 19, 9.6), ("SOURABH", 71, 19, 9.8), ("DHRUBA", 19, 20, 7.8), ("DEBDEEP", 17, 19, 8.8)]
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("ADVANCED STUDENT MANAGEMENT SYSTEM BY SOUMYA")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
while True :
    print("~    1.ADD STUDENTS\n~    2.DELETE STUDENTS\n~    3.SEARCH STUDENTS\n~    4.DISPLAY STUDENTS\n~    5.CALCULATE AVERAGE CGPA\n~    6.FIND TOPPER\n~    7.REMOVE DUPLICATES\n~    8.EXIT")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    choice=int(input("CHOSE THE OPTION :"))

# ---------------------------------ADDING NEW STUDENT DETAILS--------------------------------------

    if choice==1:
        name=input("ENTER THE NAME:")
        roll=int(input("ENTER THE ROLL NO:"))
        age=int(input("ENTER THE AGE:"))
        cgpa=float(input("ENTER THE CGPA:"))
        students.append((name.upper(),roll,age,cgpa))

# ---------------------------------REMOVING STUDENT DETAILS--------------------------------------

    elif choice==2:
        rname=input("ENTER THE STUDENT NAME TO REMOVE:")
        for i in students:
            if rname in i:
                y=students.index(i)
                students.pop(y)

# ---------------------------------SEARCHING STUDENT DETAILS--------------------------------------

    elif choice==3:
        sname=input("ENTER THE STUDENT NAME TO SEARCH:")
        for i in students:
            if sname==i[0]:
                print(i)
                break
            else:
                print("Searching pending.......")

# ---------------------------------DISPLAY ALL DETAILS------------------------------------------- 
#       
    elif choice==4:
        print("-" * 45)
        print("NAME\t\tROLL\tAGE\tCGPA")
        print("-" * 45)
        for i in students:
            print(i[0],"\t",i[1],"\t",i[2],"\t",i[3])
        print("-" * 45)

# ---------------------------------AVERAGE CGPA FINDING--------------------------------------

    elif choice==5:
        avg=0
        for i in students:
            avg+=i[3]
        print("THE AVERAGE CGPA IS",avg/len(students))

# ---------------------------------FINDING TOP MARKS AND TOPER--------------------------------------

    elif choice==6:
        l=0
        for i in students:
            if i[3]>l:
                l=i[3]
        for j in students:
            if l==j[3]:
                print("THE TOPER IS",)
                print(j[0])

# ---------------------------------REMOVE DUPLICATE STUDENT DETAILS--------------------------------------

    elif choice==7:
        b=set(students)
        print(b)

# ---------------------------------SHUT DOWN THE SYSTEM---------------------------------------------------

    elif choice==8:
        print("SHUTTING DOWN.......")
        print("DROPPED THE SYSTEM")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        break

# ---------------------------------WRONG INPUT ADDED------------------------------------------------------

    else:
        print("PLESE ENTER CORRECT SEQUENCE")

            ##########--------MADE BY SOUMYAJIT--------##########
            
# ---------------------------------END OF CODE-------------------------------------------------------------