class Student:

    def __init__(self, name, rollno):
        self.name = name
        self.rollno = rollno

    def study(self):
        print(self.name, "is studying")


student1 = Student("miso", 19)
student2 = Student("loki", 21)

student1.study()
student2.study()
