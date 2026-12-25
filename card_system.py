# name: Ahmed

class SmartCard:

    company = "CityLink"
    MAX_ATTEMPTS = 3
    def __init__(self, owner, pin, balance=0):
        self.owner = owner
        self.__pin = pin
        self.__balance = balance
        self.__failed = 0
        self.__locked = False
        self.__history = []

    def _record(self, text):
        self.__history.append(text)

    def check_pin(self, pin):
        if self.__locked:
            return False
        if pin == self.__pin:
            self.__failed = 0
            return True
        self.__failed += 1
        if self.__failed >= self.MAX_ATTEMPTS:
            self.__locked = True
            self._record("Card locked")
        return False

    def top_up(self, amount):
        if amount <= 0:
            raise ValueError("Top-up must be more than 0")
        self.__balance += amount
        self._record(f"Top-up +{amount}")

    def pay(self, fare, pin, note="Fare"):
        if self.__locked:
            return "Card is locked"
        if not self.check_pin(pin):
            if self.is_locked():
                return "Card is locked"
            return "Wrong PIN"
        if fare > self.__balance:
            return "Not enough balance"
        self.__balance -= fare
        self._record(f"{note} -{fare}")
        return f"Paid {fare}. Balance: {self.__balance}"

    def transfer(self, other, amount, pin):
        result = self.pay(amount, pin, f"Sent to {other.owner}")
        if result.startswith("Paid"):
            other.top_up(amount)
            return f"Sent {amount} to {other.owner}"
        return result

    def get_balance(self):
        return self.__balance

    def is_locked(self):
        return self.__locked

    def show_history(self):
        for i, item in enumerate(self.__history, start=1):
            print(f"{i}. {item}")

    def __str__(self):
        status = "LOCKED" if self.__locked else "active"
        return f"{self.owner} | {self.company} | balance {self.__balance} | {status}"


amina = SmartCard("Amina", "4821", 1000)
brian = SmartCard("Brian", "7390", 200)
halima = SmartCard("Halima", "1155")

cards = [amina, brian, halima]
for card in cards:
    print(card)

print(amina.pay(80, "4821"))
print(amina.pay(80, "1111"))
print(brian.pay(500, "7390"))

print(amina.transfer(halima, 300, "4821"))

for amount in [250, -50]:
    try:
        halima.top_up(amount)
        print(f"Top-up OK: {amount}")
    except ValueError as e:
        print(f"Error: {e}")

print(brian.pay(50, "0000"))
print(brian.pay(50, "1234"))
print(brian.pay(50, "9999"))
print(brian.pay(50, "7390"))

for card in cards:
    print(card)

print("Amina's history:")
amina.show_history()
print("Brian's history:")
brian.show_history()

total = 0
for card in cards:
    total += card.get_balance()
print(f"Total on all cards: {total}")

locked = [card.owner for card in cards if card.is_locked()]
print(f"Locked: {locked}")

brian.balance = 99999
print(brian.get_balance())

assert amina.get_balance() == 620
assert halima.get_balance() == 550
print("All tests passed")