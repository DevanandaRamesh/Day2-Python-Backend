class Student:

    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print("\nStudent Details")
        print("----------------")
        print("Name   :", self.name)
        print("Age    :", self.age)
        print("Course :", self.course)

student1 = Student("Tara", 22, "MCA")
student2 = Student("Megha", 21, "BCA")

student1.display()
student2.display()