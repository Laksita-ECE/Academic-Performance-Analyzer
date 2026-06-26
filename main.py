from gpa_module import calculate_gpa
from cgpa_module import calculate_cgpa
from predictor_module import predict_gpa
from analysis_module import performance_analysis

print("===== Welcome To Academic Performance Analyzer =====")
print("please select your purpose")
print("1. Calculate GPA")
print("2. Calculate CGPA")
print("3. Predict Required GPA")
print("4. Performance Analysis")
print("5. Exit")

print("                          ")
choice = int(input("Enter your choice: "))
print("You selected:", choice)


if choice == 1:
    calculate_gpa()
elif choice == 2:
    calculate_cgpa()
elif choice == 3:
    predict_gpa()
elif choice == 4:
    performance_analysis()
elif choice == 5:
    print("Thank you for using Academic Performance Analyzer")
else:
    print("Invalid Choice")
