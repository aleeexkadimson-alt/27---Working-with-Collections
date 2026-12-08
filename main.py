students = {
    "s01": {"name": "Teston", "group": "Python263", "grades": [12, 12, 12]},
    "s02": {"name": "Kate", "group": "Python263", "grades": []},
    "s03": {"name": "Tom", "group": "CSharp263", "grades": [11]},
    "s04": {"name": "Bob", "group": "CSharp263", "grades": [7, 2]},
    "s05": {"name": "Arthur", "group": "Python263", "grades": []},
    "s06": {"name": "Jane", "group": "CSharp263", "grades": [12, 11, 12]},
    "s07": {"name": "Sam", "group": "Python263", "grades": [9, 8, 9]},
    "s08": {"name": "Todd", "group": "Python263", "grades": [9, 8, 9]},
    "s09": {"name": "Rick", "group": "Python262", "grades": [12, 12, 12, 11, 12]},
    "s10": {"name": "Alice", "group": "CSharp263", "grades": [4, 3, 5]},
}

all_command = {
    "help":"Show all commands",
    "exit": "Ends program",
    "st": "Show all students data",
    "st <ID>": "Show selected student data",
    "st_set_name<ID><name>":"Changes student name",
    "st_set_group<ID><group>":"Changes student group",
    "st_add_grade<ID><grade>":"Add a new grade",
    "st_rm_grade<ID><position>":"Removes a grade by position",
    "st_ch_grade<ID><position><grade>":"Changes a grade",
    "st_stats":"Shows average grades of all students",
    "st_stats_best":"Show the best student",
    "st_stats_best<num>":"Show the top students ranking",
    "st_stats_worst":"Show the worst student",
    "st_stats_worst<num>":"Shows the worst students ranking",
    "st_group":"Shows students by groups",
    "st_group_best":"Shows the best student in each group",
    "st_group_best<num>":"Shows the top students in each groups",
    "st_group_worst":"Shows the worst student in each group",
    "st_group_worst<num>":"Shows the worst students in each group"

}
while True:
    entered = input("Enter command: ").split()
    if len(entered) == 0:
        continue
    command = entered[0]
    print()
    if command == "help":
        for key in all_command.keys():
            print(f"{key} - {all_command[key]}")

    elif command == "exit":
        print("Goodbye!")
        break

    elif command == "st":
        if len(entered) == 1:
            print("ID-Name-Group-Grades")

            for st_id in students:
                student = students[st_id]
                grades = student["grades"].copy()
                

                if len(grades) == 0:
                    grades_str = "-"
                    avg_grade = "N/A"
                else:
                    grades_str =" ".join(map(str,grades))
                    grades_sum = sum(grades)
                    avg_grade = (f"{grades_sum / len(grades):.2f}")

                print(f"{st_id} - {student['name']} - {student['group']} - {grades_str} - Average: {avg_grade}")
        elif len(entered) == 2:

            st_id = entered[1]

            if st_id not in students:
                print("Students ID not found")
                continue

            student = students[st_id]
            grades = student["grades"]

            if len(grades) == 0:
                grades_str = "-"
                avg_grade = "N/A"
            else:
                grades_str =" ".join(map(str,grades))
                grades_sum = sum(grades)
                avg_grade = (f"{grades_sum / len(grades):.2f}")
            
            print(f"{st_id} - {student['name']} - {student['group']} - {grades_str} - Average: {avg_grade}")

        else:
            print("Invalid number of arguments. Type help")


    elif command == "st_add":
        st_id = input("Enter student ID: ")
        if st_id in students:
            print("Student with this ID already name: ")
            continue
        if st_id == "" or " " in st_id:
            print("Invalid student ID")
            continue
        st_name = input("Enter student name: ").strip()
        if st_name == "" or " " in st_name:
            print("Invalid student name")
            continue
        st_group = input("Enter student group: ")
        if st_group == "" or " " in st_group:
                    print("Invalid student group")
                    continue
        student = {
            "name": st_name,
            "group": st_group, 
            "grades": []
            }
        
        students[st_id] = student
        print("Student added!")


    elif command == "st_rm":
        if len(entered) != 2:
            print("Invalid number of arguments. Type help")
            continue

        st_id = entered[1]

        if st_id not in students:
            print("Students ID not found")
            continue

        del students[st_id]
        print("Student removed!")


    elif command == "st_set_name":
        if len(entered)!= 3:
            print("Invalid number of arguments. Type helps")
            continue

        st_id = entered[1]
        st_name = entered[2]

        if st_id not in students:
            print("Stufents ID not found")
            continue
        students[st_id]["name"] = st_name

        print("Name updated")


    elif command == "st_set_group":
        if len(entered)!= 3:
            print("Invalid number of arguments. Type help")
            continue

        st_id = entered[1]
        st_group = entered[2]

        if st_id not in students:
            print("Stufents ID not found")
            continue
        students[st_id]["group"] = st_group
        print("Group updated")


    elif command == "st_add_grade":
            if len(entered)!= 3:
                print("Invalid number of arguments. Type help")
                continue
    
            st_id = entered[1]
            grade = entered[2]
            students[st_id]["grades"].append(grade)
    
            if st_id not in students:
                print("Stufents ID not found")
                continue
            if not grade.isdigit() or int(grade) < 1 or int(grade) > 12:
                print("Invalid grade.Grade must be from 1 to 12")
                continue

            students[st_id]["grades"].append(int(grade))
            print("Group updated")

    elif command == "st_rm_grade":
        if len(entered) !=3:
            print("Invalid number of arguments.Type help")
            continue

        st_id = entered[1]
        position = entered[2]

        if st_id not in students:
            print("Students ID not found")
            continue

        if not position.isdigit() or int(position) < 1:
            print("Invalid grade position")
            continue
        position = int(position)

        if position > len(students[st_id]["grades"]):
            print("Invalid grade position")
            continue

        students[st_id]["grades"].pop(position-1)
        print("grade removed")

    elif command =="st_ch_grade":
        if len(entered)!= 4:
            print("Invalid number of arguments. Type help")
            continue

        st_id = entered[1]
        position = entered[2]
        grade = entered[3]


        if st_id not in students:
            print("Student ID not found")
            continue

        if not position.isdigit() or int(position) < 1:
            print("Invalid grade position")
            continue

        position = int(position)

        if position > len(students[st_id]["grades"]):
            print("Invalid grade position")
            continue

        if not grade.isdigit() or int(grade) < 1 or int(grade) > 12:
            print("Invalid grade.Grade must be from 1 to 12")
            continue
        students[st_id]["grades"][position-1] = int(grade)
        print("Grade changed")

    elif command== "st_stats":
        if len(entered) != 1:
            print("Invalid number of arguments.Type help")
            continue
        if len(students) == 0:
            print("Journal is empty")
            continue

        for st_id in students:
            student = students[st_id]
            grades = student["grades"]

            if len(grades) == 0:
                avg_grade = "N/A"
            else:
                avg_grade = (f"{sum(grades)/ len(grades):.2f}")
            print(f"{st_id} - {student['name']} - {student['group']} - {avg_grade}")

    elif command  == "st_stats_best":
        if len(entered) > 2:
            print("Invalid number od arguments. Type help")
            continue
        best_students = []

        for st_id in students:
            grades = students[st_id]["grades"]

            if len(grades) > 0:
                average = sum(grades) / len(grades)
                best_students.append((st_id,average))

        if len(best_students) == 0:
            print("No students with grades")
            continue
        best_students.sort(key=lambda x:x[1], reverse= True)

        if len(entered) == 1:
            num = 1
        else:
            if not entered[1].isdigit() or int(entered[1]) < 1:
                print("Invalid number. Type help")
                continue
            num=int(entered[1])
        print("Ranking(ID-Name-Group-Average-Grades):")

        for st_id, average in best_students[:num]:
            student = students[st_id]
            grades = " ".join(map(str,student["grades"]))
            print(f"{st_id} - {student['name']} - {student['group']} - {average:.2f} - {grades}")    

    elif command == "st_stats_worst":
        if len(entered) > 2:
            print("Invalid number of arguments. Type help")
            continue

        worst_students = []
        for st_id in students:
            grades = students[st_id]["grades"]
            if len(grades) > 0:
                average = sum(grades) / len(grades)
                worst_students.append((st_id, average))
        if len(worst_students) == 0:
            print("No students with grades")
            continue
        worst_students.sort(key=lambda x:x[1])
        if len(entered) == 1:
            num = 1
        else:
            if not entered[1].isdigit() or int(entered[1]) < 1:
                print("Invalid number.Type help")
                continue
            num = int(entered[1])
        print("Ranking(ID - Name - Group - Average - Grades):")
        for st_id, average in worst_students[:num]:
            student = students[st_id]
            grades = " ".join(map(str,student["grades"]))
            print(f"{st_id} - {student['name']} - {student['group']} -{average:.2f} - {grades}")
        
    elif command =="st_group":
        if len(entered) != 1:
            print("Invalid number of arguments. Type help")
            continue
        if len(students) == 0:
            print("Journal is empty")
            continue
        groups = []
        for st_id in students:
            st_group = students[st_id]["group"]
            if st_group not in groups:
                groups.append(st_group)
        for group in groups:
            print(f"Group: {group}")

            for st_id in students:
                student = students[st_id]
                if student["group"] == group:
                    grades = student["grades"]
                    if len(grades) == 0:
                        average = "N/A"
                        grades_str = "-"
                    else:
                        average = (f"{sum(grades) / len(grades):.2f}")
                        grades_str = " ".join(map(str,grades))

                    print(f"{st_id} - {student['name']} - {average} - {grades_str}")    

    elif command == "st_group_best":
        if len(entered) > 2:
            print("Invalid number of arguments. Type help")
            continue
        if len(entered) == 1:
            num = 1
        else:
            if not entered[1].isdigit() or int(entered[1]) < 1:
                print("Invalid number. Type help")
                continue
            num = int(entered[1])
        groups = []
        for st_id in students:
            group = students[st_id]["group"]
            if group not in groups:
                groups.append(group)
        for group in groups:
            print(f"Group: {group}")
            group_best = []

            for st_id in students:
                student = students[st_id]
                if student["group"] == group:
                    grades = student["grades"]
                    if len(grades) > 0:
                        average = sum(grades) / len(grades)
                        group_best.append((st_id,average))
            if len(group_best) ==0:
                print("No students with grades")
                continue

            group_best.sort(key=lambda x:x[1], reverse=True)

            for st_id, average in group_best[:num]:
                student = students[st_id]
                grades = " ".join(map(str,student["grades"]))

                print(f"{st_id} - {student['name']} - {average:.2f} - {grades}")

    elif command == "st_group_worst":
        if len(entered) > 2:
            print("Invalid number of arguments. Type help")
            continue
        if len(entered) == 1:
            num = 1
        else:
            if not entered[1].isdigit() or int(entered[1]) < 1:
                print("Invalid number. Type help")
                continue
            num = int(entered[1])
        groups = []

        for st_id in students:
            group = students[st_id]["group"]
            if group not in groups:
                groups.append(group)
        for group in groups:
            print(f"Group: {group}")

            group_worst = []

            for st_id in students:
                student = students[st_id]

                if student["group"] == group:
                    grades = student["grades"]

                    if len(grades) > 0:
                        average= sum(grades) / len(grades)
                        group_worst.append((st_id,average))

                    if len(group_worst) == 0:
                        print("No students with grades")
                        continue
                    group_worst.sort(key=lambda x:x[1])

                    for st_id,average in group_worst[:num]:
                        student = students[st_id]
                        grades = " ".join(map(str,student["grades"]))

                        print(f"{st_id} - {student['name']} - {average:.2f} - {grades}")



















     

    else:
        print("Command not found.Enter 'help' for all commands")   

    print()