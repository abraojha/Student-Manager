student = {}

while True:
    print("\n----STUDENT MANAGER APP----")
    print("1. Add student")
    print("2. View all students")
    print("3. Check results")
    print("4. Exit")
    
    choice = input("Enter your choice: ")

    #Logic for Add student -----

    if choice == "1":
        name = input("Enter the name: ")
        marks = int(input("Enter marks: "))
        student[name] = marks
        print(f"{name} Successfully Added!")

    elif choice == "2":
        if not student:
            print("No student found!")
        else:
            for name, marks in student.items():
                print(f"{name} : {marks}")
    
    elif choice == "3":
        name = input("Enter the name of the student: ")

        if name in student:
            marks = student[name] # dic[key] = value

            if marks >= 40:
                print("PASS")
            elif marks >= 80:
                print("DISTINCTION..!!")
            else:
                print("FAIL")
            
        
        
        else:
            print("Student Not Found!")

    elif choice == "4":
        print("Exiting.....")
        break
    else:
        print("Invalid Input!")
        




