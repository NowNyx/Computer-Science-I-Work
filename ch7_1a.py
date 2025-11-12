try:
    names = ["John", "Dave", "Rose"]
    states = ["??? WA", "Houston TX", "Rainbow Falls NY"]

    jobs = ["Mech Eng", "Math Teach", "Emerg Nurse"]
    salary = [5000, 3000, 7000]

    print(names[1])
    print(states[1])
    print(jobs[1])
    print(salary[1])
    le = len(names)
    for i in range(le):
        print(names[i], states[i], jobs[i], salary[i])
        for i in range(le):
            salary[i] = salary[i] + salary[i]*0.05
except Exception:
    print("Err")