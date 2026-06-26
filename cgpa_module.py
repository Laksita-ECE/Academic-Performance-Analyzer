def calculate_cgpa():
    print("Welcome to CGPA Calculator")

    semesters = int(input("Enter number of semesters: "))

    print("You have entered", semesters, "semesters")
    total_gpa = 0
    for i in range(1, semesters + 1):
        semester_gpa = float(input("Enter GPA for semester"+str(i)+":"))
        total_gpa = total_gpa + semester_gpa
    cgpa = total_gpa / semesters
    print("\n===== CGPA RESULT =====")
    print("Your CGPA is:", round(cgpa, 2))
    
    

        
        

    
