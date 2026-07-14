class Student:

    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

student = Student("Devananda", 22, "MCA")

print(student.name)
print(student.age)
print(student.course)