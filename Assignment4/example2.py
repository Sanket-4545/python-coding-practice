class student:
    def __init__(self , name ,cgpa):
        self.name = name
        self.cgpa = cgpa
    def get_cgpa(self):
        return self.cgpa
stu1 = student("Sanket" , 10.0)
stu2 = student("Aman" , 9.9)
stu3 = student("Manoj", 9.8)
        
print(f"{stu1.name} has CGPA = {stu1.get_cgpa()}")
print(f"{stu2.name} has CGPA = {stu2.get_cgpa()}")
print(f"{stu3.name} has CGPA = {stu3.get_cgpa()}")