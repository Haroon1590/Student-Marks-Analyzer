thisdict ={"Ali":{"math":90,"eng":80},"Haroon":{"urdu":90,"isl":70},"kashif":{},"Dawood":{}}
subject_Set={"math","eng","urdu","phy","chem","bio","comp","isl","pak_studies"}
def add_student(name):
    thisdict[name]={}


def add_marks(name, subject, marks):
    thisdict[name][subject]=marks


def get_average(name):
    marks= list(thisdict[name].values())
    totalMarks=sum(marks)
    avg=0
    if len(marks)>0: 
        avg=totalMarks/len(marks)
    return avg

def get_highest_scorer(subject):
    bmarks = 0
    amarks= 0
    highscorer=None
    if subject not in subject_Set:
        return "error"
    for name in thisdict:
        if subject in thisdict[name]:
            bmarks=thisdict[name][subject]
            if bmarks > amarks:
                marks=amarks
                amarks=bmarks
                bmarks=marks
                highscorer=name
    return highscorer,amarks
             
def get_top_student():
    bavg=0
    aavg=0
    highscorer=None
    for name in thisdict:
        bavg=get_average(name)
        if bavg > aavg:
            tavg=aavg
            aavg=bavg
            bavg=tavg
            highscorer=name
    return highscorer,aavg

def class_average(subject):
    if subject not in subject_Set:
        return "error"
    sum=0
    count=0
    for name in thisdict:
        if subject in thisdict[name]:
            sum+=thisdict[name][subject]
            count+=1
    
    if count>0:
        class_avg=sum/count
    return class_avg

def assign_grade(marks):
    if marks>=90:
        return "A"
    elif marks>=80:
        return "B"
    elif marks>=70:
        return "C"
    elif marks>=60:
        return "D"
    else:
        return "F"

def display_report(name):
    print("===============",name ,"\'s marks report==============")
    print(thisdict[name])
    print("Average: ",get_average(name))
    marks=list(thisdict[name].values())
    for x in range(len(marks)):
        print("Grade: ",assign_grade(marks[x]))




print("===============STUDENT MARKS MANAGEMENT SYSTEM==============")
print("1. Add Student\n2. Add Marks\n3. Get Average Marks\n4. Get Highest Scorer in a Subject\n5. Get Top Student\n6. Class Average in a Subject\n7. Display Report\n8. Exit")
for x in range(100):
    choice=int(input("Enter your choice: "))
    if choice==1:
        name=str(input("Enter student name: "))
        add_student(name)
    elif choice==2:
        name=str(input("Enter student name: "))
        subject=str(input("Enter subject: "))
        marks=int(input("Enter marks: "))
        add_marks(name,subject,marks)
    elif choice==3:
        name=str(input("Enter student name: "))
        print("Average Marks: ",get_average(name))
    elif choice==4:
        subject=str(input("Enter subject: "))
        highscorer,marks=get_highest_scorer(subject)
        print("Highest Scorer in ",subject," is ",highscorer," with marks ",marks)
    elif choice==5:
        highscorer,avg=get_top_student()
        print("Top Student is ",highscorer," with average marks ",avg)
    elif choice==6:
        subject=str(input("Enter subject: "))
        avg=class_average(subject)
        print("Class Average in ",subject," is ",avg)
    elif choice==7:
        name=str(input("Enter student name: "))
        display_report(name)
    elif choice==8:
        break
    else:
        print("Invalid Choice")