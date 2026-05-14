def calculate_grade(scores):
    avg = sum(scores) / len(scores)

    if avg >= 90:
        grade = "A"
    elif avg >= 80:
        grade = "B"
    elif avg >= 70:
        grade = "C"
    else:
        grade = "재시험"

    return avg, grade


# 사용 예시
scores = [85, 90, 78]
avg, grade = calculate_grade(scores)
print("평균:", avg)
print("등급:", grade)