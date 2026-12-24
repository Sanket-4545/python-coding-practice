class Employee:
    start_time = "9AM"
    end_time = "5PM"

    def changeEnd_time(self,end_time):
        self.end_time = end_time
class Teacher(Employee):
    def __init__(self,subject):
        self.subject = subject

t1 = Teacher("Math")
t1.changeEnd_time("4PM")
print(t1.subject, t1.start_time, t1.end_time)
        