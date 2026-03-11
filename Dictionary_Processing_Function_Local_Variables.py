def find_top_performer(student_scores):
    highest_score = 0
    top_student = ""

    for student, score in student_scores.items():
        if score > highest_score:
            highest_score = score
            top_student = student

    return top_student

scores = {
    "Rahul": 85,
    "Priya": 92,
    "Amit": 78,
    "Sneha": 95,
    "Karan": 88
}

top = find_top_performer(scores)

print(f"Top Performer: {top} with score {scores[top]}")