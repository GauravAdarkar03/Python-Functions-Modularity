def calculate_average(subject1, subject2, subject3):

    average_score = subject1+subject2+subject3 / 3
    return average_score

def assign_grade(average_score):

    if average_score >=90 and average_score <=100:
        return 'A'
    elif average_score >= 80:
        return 'B'
    elif average_score >=70:
        return 'C'
    elif average_score >= 60:
        return 'D'
    else:
        return 'F'
    
average1 = calculate_average(85,92,78)
grade1=assign_grade(average1)
print("\nAverage and Grade calculation:")
print(f"Student1 Average = {average1}, Grade = {grade1}\n")

average2 = calculate_average(72,68,75)
grade2=assign_grade(average2)
print(f"Student2: {average2}, Grade = {grade2}\n")

average3 = calculate_average(95,88,91)
grade3=assign_grade(average3)
print(f"Student3: {average3}, Grade : {grade3}\n")