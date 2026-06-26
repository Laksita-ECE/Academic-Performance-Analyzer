def predict_gpa():
    print("Welcome to GPA Predictor")

    current_cgpa = float(input("Enter your current CGPA: "))
    completed_semesters = int(input("Enter completed semesters: "))
    total_semesters = int(input("Enter total semesters: "))
    target_cgpa = float(input("Enter your target CGPA: "))

    current_points = current_cgpa * completed_semesters
    target_points = target_cgpa * total_semesters
    remaining_grade_points = target_points - current_points
    remaining_semesters = total_semesters - completed_semesters
    required_gpa = remaining_grade_points / remaining_semesters
    

    print("\n===== GPA PREDICTION RESULT =====")
    print("Required GPA:", round(required_gpa, 2))

    if required_gpa <= 10:
        print("Congratulations! Your target CGPA is achievable.")
    else:
            print("Sorry!")
            print("Your target CGPA is not achievable with the remaining semesters.")        

    
    
    
    

    
