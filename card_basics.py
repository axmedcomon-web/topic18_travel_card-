# Name:Ahmed

class Plain:
    pass

print(Plain())


class TravelCard:
  
    company = "CityLink"

 
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def top_up(self, amount):
        if amount <= 0:
            print("Top-up must be more than 0")
        else:
            self.__balance += amount

    def pay(self, fare):
        if fare > self.__balance:
            print("Not enough balance")
        else:
            self.__balance -= fare

    def get_balance(self):
        return self.__balance

    def __str__(self):
        return f"{self.owner}'s card: {self.__balance}"


c1 = TravelCard("Amina", 500)
c2 = TravelCard("Omar") 
c1.top_up(300)
c1.pay(150)
c1.pay(2000)
c2.top_up(0)
c2.top_up(200)
print(c1.get_balance(), c2.get_balance())


print(c1)  
print(c2) 

print(c1.company, c2.company)
TravelCard.company = "CityLink Express"
print(c1.company, c2.company)

c1.owner = "Amina Yusuf"
print(c1)

print(c1.__balance)