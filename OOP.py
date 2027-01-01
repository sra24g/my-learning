class Student:
    name = "aran"
    #default consturcture
    def __init__(self):
        pass
    #paramiterized constructure
    def __init__(self,name,age,marks):
        self.name = name
        self.age = age
        self.marks = marks
        print("Create new student database")
s1 = Student("Karan",23,78)
print(s1.name,s1.age,s1.marks)

