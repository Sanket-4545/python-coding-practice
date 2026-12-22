class Emplyees:
    def __init__(self ,name , salary ,address):
        self.name = name
        self.salary = salary
        self.address = address
    def get_information(self):
        return self.salary,self.address

emply1 = Emplyees("Raju",4000 , "Solapur")

print(f"{emply1.name} having Salary and address is = {emply1.get_information()}")