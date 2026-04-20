# 18-m
class AgeCheck:
    def __init__(self, age):
        self.age = age

    def is_adult(self):
        if self.age >= 18:
            print("Voyaga yetgan")
        else:
            print("Voyaga yetmagan")

a1 = AgeCheck(16)

a1.is_adult()
