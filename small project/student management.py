list=[]
while True:
    print("     STUDENT MANAGEMENT SYSTEM     ")
    print("=======MENU=======")
    print("1=Adding details")
    print("2=Updating")
    print("3=Deleting")
    print("4=Show all data")
    print("5=Searching details")
    print("6=Total no.of students")
    print("7=topper")
    print("8=exit")
    print("-----------------------------")
    n=int(input("Enter no.:"))
    if n==1:
        Name=input("Enter student name:")
        yourclass=input("Enter your class with section:") 
        rollno=int(input("Enter roll no.:"))
        maths=int(input("Enter your maths marks:"))
        science =int(input("Enter your science marks:"))
        sst_marks=int(input("Enter your sst marks:"))
        english=int(input("Enter your english marks:"))
        hindi= int(input("Enter your hindi marks::"))
        marks=maths,science,sst_marks,english,hindi
        total=sum(marks)
        avg=total/len(marks)
        if avg>=90:
            grade="A+"
        elif avg>=80:
            grade="A"
        elif avg>=70:
            grade="B"
        elif avg>=60:
            grade="C"
        elif avg>=50:
            grade="D"
        else:
            grade="F"
        x=[Name,yourclass,rollno,maths,science,sst_marks,english,hindi,total,avg,grade]

        for i in list:
            if i[2]==rollno:
                print("Roll number already exists!")
                break
        else:
            list.append(x)
            print("Adding details successfully....THANKYOU")
    elif n==2:
        Roll=int(input("Enter roll no. :"))
        for i in list:
            if i[2]==Roll:
                Newname=input("Enter new name, press enter to keep old ")
                if Newname !="":
                    i[0]=Newname
                Newclass=input("Enter your updated class with section: press enter to keep old ") 
                if Newclass !="":
                    i[1]=Newclass
                New_maths=input("Enter your updated Maths marks: press enter to keep old ")
                if New_maths !="":
                    i[3]=int(New_maths)
                New_science=input("Enter your updated science marks: press enter to keep old ")
                if New_science !="":
                    i[4]=int(New_science)
                New_sst=input("Enter your updated sst marks: press enter to keep old ")
                if New_sst !="":
                    i[5]=int(New_sst)
                New_english=input("Enter your updated english marks: press enter to keep old ")
                if New_english !="":
                    i[6]=int(New_english)
                New_hindi=input("Enter your updated hindi marks: press enter to keep old ")
                if New_hindi !="":
                    i[7]=int(New_hindi)
                y=(i[3]),(i[4]),(i[5]),(i[6]),(i[7])
                i[8]=sum(y)
                i[9]=i[8]/len(y)
                if i[9]>=90:
                    i[10]="A+"
                elif i[9]>=80:
                    i[10]="A"
                elif i[9]>=70:
                    i[10]="B"
                elif i[9]>=60:
                    i[10]="C"
                elif i[9]>=50:
                    i[10]="D"
                else:
                    i[10]="F"
                print("Updation successfully....THANKYOU")  
                break
        else:
            print("This roll no. is not present in list")
    elif n==3:
        delete_roll=int(input("Enter roll no. that you want to delete:"))
        for i in list:
            if i[2]==delete_roll:
                confirm=input("Are you sure you want to delete? (yes/no): ")
                if confirm=="yes":
                    list.remove(i)
                    print("Deleted successfully.....THANKYOU")
                    break
                else:
                    print("Deletion cancelled")
                    break
        else:
            print("student not found")
    elif n==4:
        for i in list:
            print("-----------------------------")
            print("Name:",i[0])
            print("Class:",i[1])
            print("Roll No.:",i[2])
            print("Maths:",i[3])
            print("Science:",i[4])
            print("Sst:",i[5])
            print("English:",i[6])
            print("Hindi:",i[7])
            print("Total:",i[8])
            print("Average:",i[9])
            print("Grade:",i[10])
    elif n==5:
        search_roll=int(input("Enter roll no. you want to search:"))
        for i in list:
            if i[2]==search_roll:
                print("Name:",i[0])
                print("Class:",i[1])
                print("Roll:",i[2])
                print("Maths marks:",i[3])
                print("Science marks:",i[4])
                print("Sst marks:",i[5])
                print("English marks:",i[6])
                print("Hindi marks:",i[7])
                print("Total:",i[8])
                print("Avg:",i[9])
                print("Grade:",i[10])
                break
        else:
            print("Student not found")
    elif n==6:
        print("Total no. of students is ",len(list))
    elif n==7:
        if len(list)==0:
            print("no student available")
        else: 
            topper=list[0]
            for i in list:
                if i[9]>topper[9]:
                    topper=i
            print("the class Topper is",topper[0],"from class",topper[1],"of roll no.",topper[2],"with total marks",topper[8],"out of 500 with average",topper[9])
    elif n==8:
        break
    else:
        print("Something went wrong")
print("THANKYOU FOR VISITING US....")