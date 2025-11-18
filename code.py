print("welcome to student grade management system!")
print("1. create a student\n2. update a student\n3. view created students\n4. search student\n5. delete student\n6. quit")
choice = None
database = {

}

while True:
    choice = input("enter your choice: ")
    if choice.lower() == "quit" or choice == "6" :
        break

    if choice == "1":
        namedata = input("enter student name: ")
        gradedata = input("enter student grade: ")
        database[namedata] = gradedata

    elif choice == "2":
        old_name = input("enter the student's name whose value is to be updated: ")

        if old_name in database:
            new_name = input("enter the new name: ")
            new_grade = input("enter the new grade value: ")
            if new_name == old_name:
                database[old_name] = new_grade
            
            elif new_name in database:
                print(f"{new_name} already exists.")
            
            else:
                database[new_name] = new_grade
                del database[old_name]

        else:
            print(f"no student named {old_name}")

    elif choice == "3":
        if database != {

        }:
            print("-"*50)
            print("\t\tstudent details")
            print("-"*50)
            print("\t student \t\t marks")
            print("-"*50)
            for namedata,gradedata in database.items():
                print(f"\t{namedata} \t\t: \t\t{gradedata}")
            print("-"*50)
        else:
                print("no student found")


    elif choice == "4":
        asked_data = input("enter the student's name: ")
        if asked_data in database:
            print(f"NAME : {asked_data}")
            print(f"GRADE : {database[asked_data]}")

        else:
            print(f"no student named {asked_data}")


    elif choice == "5":
        delete_data = input("enter the student's name whose data is to be deleted: ")
        if delete_data in database:
            del database[delete_data]
            print("student deleted successfully")

        elif delete_data not in database:
            print(f"no student named {delete_data}")