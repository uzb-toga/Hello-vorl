#Birinchi
class Person:
    def __init__(self, name, age):
        self.name = name    
        self.age = age      

    def get_info(self):
        return f"Name: {self.name}, Age: {self.age}"
    
#ikkinchi

class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)    

        self.__grade = grade

    def get_grade(self):
        return self.__grade

    def set_grade(self, new_grade):
        self.__grade = new_grade

    def get_info(self):
        return f"Student: {self.name}, Age: {self.age}, Grade: {self.__grade}"
    

s1 = Student("Jasur", 17, 62)

print(s1.get_info())

s1.set_grade(100)

print(s1.get_info())

#uchinchi

class Person:
    def __init__(self, name, age):
        self.name = name      
        self.age = age        

    def get_info(self):

        return f"Ism: {self.name}, Yosh: {self.age}"


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)  
        self.subject = subject       


    def get_info(self):
        return f"O'qituvchi: {self.name}, Yosh: {self.age}, Fan: {self.subject}"
    
t1 = Teacher("Akmal", 40, "Matematika")

print(t1.get_info())

#tortinchi
class School:
    def __init__(self, student, teachers):
        self.student = student
        self.teachers = teachers

    def add_student(self, student):
        self.student.append(student)

    def add_teacher(self, teacher):
        self.teachers.append(teacher)

    def show_all(self):
        print(self.student, self.teachers)

    def find_person(self, name):
        r_name = ""
        for i in self.student:
            if i == name:
                r_name = i
        if r_name != name:
            print("Bunday ism yo'q")
        print(r_name)

    @staticmethod
    def school_info(student, teachers):
        print(f"Bu maktabda {student} ta o'quvchi va {teachers} ta o'qituvchi bor.")

s = School([], [])
s.add_student("Jasurbek")
s.add_student("Alisher")
s.add_student("Shermat")
s.show_all()
s.find_person("s")
s.school_info(20, 2)