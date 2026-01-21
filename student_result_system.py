num_students = int(input("How many students? "))

for i in range(num_students):
    print(f"\n--- Enter details for Student {i+1} ---")
    student_name = input("Name: ")
    score1 = int(input("Score 1: "))
    score2 = int(input("Score 2: "))
    score3 = int(input("Score 3: "))

    total_score = score1 + score2 + score3
    average_score = total_score / 3

    print("\n--- Student Result ---")
    print("Name:", student_name)
    print("Total Score:", total_score)
    print("Average Score:", average_score)

    if average_score >= 50:
        print("Result: PASS")
    else:
        print("Result: FAIL")
