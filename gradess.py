def grade_update(course, grade):
    print(f"This update is for course: {course}")
    grade = grade + grade*0.05
    print(f"The upgreaded grade is {grade}")
    course = "History"
    print(f"Grade before update: {grade}")
    upgrd = grade_update(course, grade)