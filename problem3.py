def analyze(names, gpas, volunteering_hours):
    zipped = zip(names, gpas, volunteering_hours)
    eligible_students = filter(lambda student: student[1] >= 3.8 or ( student[1] >= 3.5 and  student[2] > 50), zipped)
    el_s_list = list(eligible_students)
    
    el_s_list.sort(key = lambda student: (student[0], student[1], student[2] ))
    print(el_s_list)
    print(f"{el_s_list[0]}: {el_s_list[1]} / {el_s_list[2]}h")

names = ["Alice", "Bob", "Charlie", "David", "Eve"]
gpas = [3.9, 3.2, 3.6, 3.7, 3.5]
hours = [10, 100, 60, 20, 40]


analyze(names, gpas, hours)



