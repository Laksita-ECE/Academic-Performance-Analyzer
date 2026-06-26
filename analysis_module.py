def performance_analysis():
    print("Welcome to Performance Analysis")

    gpa = float(input("Enter your GPA: "))

    if gpa < 0 or gpa > 10:
        print("\nInvalid GPA!")
        print("Please enter a GPA between 0 and 10.")
        return

    print("\n===== PERFORMANCE ANALYSIS =====")
    print("Your GPA:", gpa)

    if 9.0 <= gpa <= 10:
        print("Performance: Excellent 🌟")
        print("Remark: Outstanding performance! Keep maintaining your consistency.")

    elif 8.0 <= gpa < 9.0:
        print("Performance: Very Good 👍")
        print("Remark: You are performing well. Aim for Excellence.")

    elif 7.0 <= gpa < 8.0:
        print("Performance: Good 😊")
        print("Remark: Good work. A little more effort can improve your GPA.")

    elif 6.0 <= gpa < 7.0:
        print("Performance: Average 🙂")
        print("Remark: Focus on weak subjects and practice regularly.")

    else:
        print("Performance: Needs Improvement 📚")
        print("Remark: Spend more time on fundamentals and seek help where needed.")
