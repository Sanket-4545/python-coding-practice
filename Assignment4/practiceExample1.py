class product:
    count = 0 
    def __init__(self , name ,price):
        self.name = name
        self.price = price
        product.count += 1

    @classmethod
    def get_count(cls):
        print(f"Total product in store : {cls.count}")
        
    def get_productInfo(self):
        print(f"{self.name} having price is {self.price}")

    @staticmethod
    def calc_discount(price,discount):
        print(f"Final price is of  is : {price - (price * discount/100)}")
    
p1 = product("Mobile",30_000)
p2 = product("Laptop",70_000)
p3 = product("SmarkWatch" ,3_000)


p1.get_productInfo()
product.get_count()
p1.calc_discount(p1.price,10)