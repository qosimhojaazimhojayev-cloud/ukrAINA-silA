#1
class Animal:
    type = "Kickinalar"

    def __init__(self, name, age):
        self.name = name
        self.age = age


animal1 = Animal("MY DOG", 3)
animal2 = Animal("MY CATTT", 2)

print(animal1.name, animal1.age)
print(animal2.name, animal2.age)

animal1.type = "MY BEAR"

print(animal1.type)
print(animal2.type)
#2
class Laptop:
    def __init__(self, brand, model, ram, price):
        self.brand = brand
        self.model = model
        self.ram = ram
        self.price = price

    def __str__(self):
        return f"{self.brand} {self.model} modeli {self.ram} petabayt {self.price} dollar"


laptop1 = Laptop("Acer", "boshqasini bilmiman", 16000, 99999999)
laptop2 = Laptop("HP", "faqat pavilon bilaman", 100000 , 9999999999)

print(laptop1)
print(laptop2)
#3
class Student:
    school = "Mars Space"

    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def student_info(self):
        return f"{self.name} {self.age} {self.course} {Student.school}"


student1 = Student("Qosimhoja", 12, "Python")
print(student1.student_info())
#4
class Phone:
    generatsiyasi = 5
    def __init__(self, brand, model, color):
        self.brand = brand
        self.model = model
        self.color = color

    def phone_info(self, owner):
        return f"{owner} {self.brand} {self.model} {self.color} {Phone.generatsiyasi}"
    
phone1 = Phone("Samsung", "S24 ultra", "qora")
phone2 = Phone("iPhone", "17 Pro Max", "zolotoy")
print(phone1.phone_info("Saidakmal"))
print(phone2.phone_info("Saidmakmal"))
#5
class BankAccount:
    bank_name = "karta"

    def __init__(self, egasi, balans):
        self.egasi = egasi
        self.balans = balans

    def deposit(self, miqdor):
        self.balans += miqdor

    def leeee(self, miqdor):
        self.balans -= miqdor

    def __str__(self):
        return f"{self.egasi} {self.balans} {BankAccount.bank_name}"


account = BankAccount("Saidxoja", 500)

account.deposit(200)
account.leeee(100)

print(account)
