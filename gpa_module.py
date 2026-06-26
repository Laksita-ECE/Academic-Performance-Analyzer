def calculate_gpa():
    print("Welcome to GPA Calculator")

    subjects = int(input("Enter number of subjects: "))

    print("You have entered", subjects, "subjects")

    gpa_list = []
    credit_list = []
    total_points = 0
    total_credits = 0
    for i in range(1, subjects + 1):
        GPA = float(input("Enter GPA for subject " + str(i) + ": "))
        credit = int(input("Enter Credit for subject " + str(i) + ": "))
        gpa_list.append(GPA)
        credit_list.append(credit)
        total_points = total_points + (GPA * credit)
        total_credits = total_credits + credit
    gpa = total_points / total_credits
    print("\n===== GPA RESULT =====")
    print("Your GPA is:", round(gpa, 2))
        

        
