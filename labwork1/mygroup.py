groupmates = [ 
 { 
 "name": "Александр", 
 "surname": "Иванов", 
 "exams": ["Информатика", "ЭЭиС", "Web"], 
 "marks": [4, 3, 5] 
 }, 
 { 
 "name": "Иван", 
 "surname": "Петров", 
 "exams": ["История", "АиГ", "КТП"], 
 "marks": [4, 4, 4]
 }, 
 { 
 "name": "Кирилл", 
 "surname": "Смирнов", 
 "exams": ["Философия", "ИС", "Русский"], 
 "marks": [5, 5, 5]
 },
 { 
 "name": "Алексей", 
 "surname": "Алексеев", 
 "exams": ["Математика", "Биология", "Физика"], 
 "marks": [5, 3, 4] 
 },
 { 
 "name": "Иван", 
 "surname": "Крыгин", 
 "exams": ["Английский", "Литература", "Обществознание"], 
 "marks": [5, 5, 3]
 }
]

d = float(input("Введи порог среднего балла: "))
def print_students(students): 
 print(u"Имя".ljust(15), u"Фамилия".ljust(10),  u"Экзамены".ljust(30), u"Оценки".ljust(20)) 
 for student in students:
    avg = sum(student['marks']) / len(student['marks'])
    if (avg > d):
        print(student["name"].ljust(15),  
        student["surname"].ljust(10), str(student["exams"]).ljust(30),  str(student["marks"]).ljust(20)) 
print_students(groupmates)

