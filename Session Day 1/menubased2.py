employee_skills = ["python", "sql", ".net", "ai"]

while True:
    print("\n========== Employee Skill Management ==========")
    print("1. Display Skills")
    print("2. Add Skill")
    print("3. Insert Skill")
    print("4. Update Skill")
    print("5. Remove Skill")
    print("6. Search Skill")
    print("7. Count Skills")
    print("8. Sort Skills")
    print("9. Reverse Skills")
    print("10. Copy Skills")
    print("11. Clear Skills")
    print("12. Exit")

    choice = int(input("Enter your choice: "))

    # 1. Display Skills
    if choice == 1:
        print("Employee Skills:", employee_skills)

    # 2. Add Skill
    elif choice == 2:
        skill = input("Enter skill to add: ")
        employee_skills.append(skill)
        print("Skill added successfully.")

    # 3. Insert Skill
    elif choice == 3:
        pos = int(input("Enter position: "))
        skill = input("Enter skill: ")
        employee_skills.insert(pos, skill)
        print("Skill inserted successfully.")

    # 4. Update Skill
    elif choice == 4:
        old_skill = input("Enter skill to update: ")
        if old_skill in employee_skills:
            new_skill = input("Enter new skill: ")
            index = employee_skills.index(old_skill)
            employee_skills[index] = new_skill
            print("Skill updated successfully.")
        else:
            print("Skill not found.")

    # 5. Remove Skill
    elif choice == 5:
        skill = input("Enter skill to remove: ")
        if skill in employee_skills:
            employee_skills.remove(skill)
            print("Skill removed successfully.")
        else:
            print("Skill not found.")

    # 6. Search Skill
    elif choice == 6:
        skill = input("Enter skill to search: ")
        if skill in employee_skills:
            print(f"{skill} found in the list.")
        else:
            print(f"{skill} not found.")

    # 7. Count Skills
    elif choice == 7:
        print("Total Skills:", len(employee_skills))

    # 8. Sort Skills
    elif choice == 8:
        employee_skills.sort()
        print("Skills sorted successfully.")
        print(employee_skills)

    # 9. Reverse Skills
    elif choice == 9:
        employee_skills.reverse()
        print("Skills reversed successfully.")
        print(employee_skills)

    # 10. Copy Skills
    elif choice == 10:
        copied_skills = employee_skills.copy()
        print("Copied Skills:", copied_skills)

    # 11. Clear Skills
    elif choice == 11:
        employee_skills.clear()
        print("All skills cleared.")

    # 12. Exit
    elif choice == 12:
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 12.")