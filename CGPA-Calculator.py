number_of_sem =int(input("enter number of sem: \n"))
Total_credit =0.0
Total_grade_points = 0.0

for i in range(1,number_of_sem +1):
    print(f"Sem {i}:")
    sem_credit = 0.0
    sem_grade_points = 0.0
    number_of_subject = int(input(f"enter number of subject in sem {i:02}: \n"))
    for j in range(1,number_of_subject +1):
        Credit = float(input(f"enter the cridit {j:02}:"))
        Honar_points = float(input(f"enter the Honar points {j:02}:"))
        subject_grade_points = Honar_points*Credit
        sem_credit += Credit
        sem_grade_points += subject_grade_points
        Total_credit += Credit
        Total_grade_points += subject_grade_points
        SGPA = sem_grade_points/sem_credit
    print(f"SGPA for SEM {i} is: {SGPA:0.2f}")

CGPA = Total_grade_points/Total_credit
print(f"CGPA is: {CGPA:0.2f}")