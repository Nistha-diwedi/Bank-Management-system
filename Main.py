import json
import random
import string
from pathlib import Path

class Bank:
    database = "data.json"

    def __init__(self):
        self.load()

    def load(self):
        try:
            if Path(self.database).exists():
                with open(self.database) as fs:
                    self.data = json.load(fs)
            else:
                self.data = []
        except:
            self.data = []

    def save(self):
        with open(self.database, "w") as fs:
            json.dump(self.data, fs, indent=4)

    @staticmethod
    def generate_acc():
        alpha = "".join(random.choices(string.ascii_letters, k=3))
        num = "".join(random.choices(string.digits, k=3))
        sp = random.choice("!@#$%^&*")
        arr = list(alpha + num + sp)
        random.shuffle(arr)
        return "".join(arr)

    def find_user(self, acc, pin):
        for u in self.data:
            if u["accNo"] == acc and u["pin"] == pin:
                return u
        return None

    def create_account(self, name, age, email, pin):
        if age < 18 or len(str(pin)) != 4:
            return False, "Age must be >=18 and PIN must be 4 digits"

        info = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "accNo": self.generate_acc(),
            "balance": 0
        }

        self.data.append(info)
        self.save()
        return True, info

    def deposit(self, acc, pin, amount):
        user = self.find_user(acc, pin)
        if not user:
            return False, "User not found"
        if not (0 < amount <= 10000):
            return False, "Deposit must be 1–10000"
        user["balance"] += amount
        self.save()
        return True, user["balance"]

    def withdraw(self, acc, pin, amount):
        user = self.find_user(acc, pin)
        if not user:
            return False, "User not found"
        if user["balance"] < amount:
            return False, "Insufficient funds"
        user["balance"] -= amount
        self.save()
        return True, user["balance"]

    def update_details(self, acc, pin, name=None, email=None, newpin=None):
        user = self.find_user(acc, pin)
        if not user:
            return False, "User not found"
        if name: user["name"] = name
        if email: user["email"] = email
        if newpin: user["pin"] = newpin
        self.save()
        return True, user

    def delete(self, acc, pin):
        user = self.find_user(acc, pin)
        if not user:
            return False, "User not found"
        self.data.remove(user)
        self.save()
        return True, "Deleted"
