# 💻 Quick Practice Problem (Unit 2.1)
# Create a class Laptop with a class attribute warranty = "1 Year".
# Add a method set_specs(self, brand, ram) that stores brand and ram as instance attributes.
# Outside the class, create an object l1, call set_specs, and print l1's brand and the class warranty.

# class Laptop():
#     Warranty = "1 Year"

#     def set_specs(self,brand,RAM):
#         self.brand = brand
#         self.RAM = RAM

#     def print_specs(self):
#         print(f"\nBrand : {self.brand} \nRAM : {self.RAM} \nWarranty : {self.Warranty}")


# l1 = Laptop()
# l1.set_specs("Lenovo","16GB")
# l1.print_specs()

# class Student:
#     def display(self,name,marks):
#         print(f"Name : {name} \nmarks : {marks}")

# s1 = Student()
# s2 = Student()
# s1.display("Rahul" , 85)
# s2.display("Priya" , 92)


# class Employee:
#     def set_salary(self,salary):
#         if salary >= 0: 
#             self.salary = salary
#         else:
#             print("Invalid SAlary")

#     def get_salary(self):
#         if hasattr(self,"salary"):
#             return f"Salary is : {self.salary}"
#         else:
#             return "Salary not set"

# e = Employee()
# e1 = Employee()
# e.set_salary(25000)
# e1.set_salary(-5000)
# print(e.get_salary())
# print(e1.get_salary())


# class Book:
#     def __init__(self,bookname,writer,price):
#         self.bookname = bookname
#         self.writer = writer
#         self.price = price

#     def display(self):
#         print(f"Bookname : {self.bookname} , Writer : {self.writer}")

#     def __del__(self):
#         print("Book object finalized")


# b = Book("Patil","Prithvi",200)
# b1 = Book("pawar","Atharv",200)


# b.display()
# b1.display()

# Create a parent class Person.
# Add a constructor accepting name and age.
# Add a method display_person() to display them.
# Create a child class Student that inherits Person.
# Add a method display_student() that displays the student's roll number.
# Create one Student object and display all details.

# class Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def display_person(self):
#         print(f"Name: {self.name} , Age: {self.age}")

# class Student(Person):
#     def display_student(self):
#         print("Roll no: 1")

# s = Student("Prithvi", 20)
# s.display_person()
# s.display_student()


# Create a class Father with a method father_property().
# Create a class Mother with a method mother_property().
# Create a class Child inheriting from both.
# Add a method child_property() inside Child.
# Create one Child object.
# Call all three methods.

# class Father:
#     def father_property(self):
#         print("Father owns a house")

# class Mother:
#     def mother_property(self):
#         print("Mother owns a car")

# class Child(Father,Mother):
#     def child_property(self):
#         print("Child owns a laptop")

# c = Child()
# c.father_property()
# c.mother_property()
# c.child_property()


# Create a Person class with a method display_name().
# Create an Employee class inheriting from Person, with a method display_salary().
# Create a Manager class inheriting from Employee, with a method display_department().
# Create one Manager object.
# Call all three methods using that object.

# class Person:
#     def display_name(self):
#         print("Rahul")

# class Employee(Person):
#     def display_salary(self):
#         print(50000)

# class Manager(Employee):
#     def display_department(self):
#         print("IT")

# m = Manager()
# m.display_name()
# m.display_salary()
# m.display_department()



# 1. Create a parent class Person.
# 2. Add a method display_name() that prints a person's name.
# 3. Create child class Student with a method study().
# 4. Create child class Teacher with a method teach().
# 5. Both child classes must inherit from Person.
# 6. Create one Student and one Teacher object.
# 7. Call the inherited method and their respective methods.

# class Person:
#     def __init__(self,name):
#         self.name = name

#     def display_name(self):
#         print(f"Name: {self.name}")

# class Student(Person):
#     def study(self):
#         print("Student is studying")

# class Teacher(Person):
#     def teach(self):
#         print("Teacher is teaching")

# s = Student("Rahul")
# t = Teacher("Amit")

# s.display_name()
# s.study()

# t.display_name()
# t.teach()


# 1. Create a Person class with a display() method.
# 2. Create Student(Person) with a study() method.
# 3. Create Employee(Person) with a work() method.
# 4. Create Intern(Student, Employee) with an internship() method.
# 5. Create one Intern object.
# 6. Call all four methods using that object.
# Person details
# Student is studying
# Employee is working
# Intern is doing internship

# class Person:
#     def display(self):
#         print("Person details")

# class Student(Person):
#     def study(self):
#         print("Student is studying")

# class Employee(Person):
#     def work(self):
#         print("Employee is working")

# class Intern(Student,Employee):
#     def internship(self):
#         print("Intern is doing internship")


# i = Intern()
# i.display()
# i.study()
# i.work()
# i.internship()



# Parent class: Person
# - Constructor accepts name and age.
# - Method display_person() displays both.
# Child class: Student
# - Inherits Person.
# - Constructor accepts name, age and roll_no.
# - Use super() to initialize the parent's attributes.
# - Initialize roll_no inside Student.
# - Method display_student() displays all three details.
# Create an object:

# class Person:
#     def __init__(self,name,age):
#         self.name = name 
#         self.age = age

#     def display_person(self):
#         print(f"Name: {self.name} \nAge: {self.age}")

# class Child(Person):
#     def __init__(self, name, age, roll_no):
#         super().__init__(name, age)
#         self.roll_no = roll_no

#     def display_student(self):
#         print(f"Roll no: {self.roll_no}")

# c = Child("Prithviraj" , 20 , 142)
# c.display_person()
# c.display_student()





# 1. Create a parent class Shape.
# 2. Define a method area() that prints "Area is not defined".
# 3. Create a child class Rectangle.
# 4. Override area() to calculate length × breadth.
# 5. Create another child class Circle.
# 6. Override area() to calculate \(3.14 \times r \times r\).
# 7. Create objects of Rectangle and Circle and call their area() methods.
# Expected output:
# Rectangle Area: 200
# Circle Area: 314.0

# class Shape:
#     def area(self):
#         print("Area is not defined")

# class Rectangle(Shape):
#     def __init__(self,length,breadth):
#         self.length = length
#         self.breadth = breadth
        
#     def area(self):
#         print("Area of rectangle: ", self.length * self.breadth)

# class Circle(Shape):
#     def __init__(self,radius):
#         self.radius = radius

#     def area(self):
#         print("Area of circle: ", 3.14 * self.radius * self.radius)

# r = Rectangle(20,10)
# c = Circle(10)

# r.area()
# c.area()
        
        
# Create the same diamond inheritance structure:
# - A has a method display() printing "Inside A".
# - B inherits A and overrides display(), printing "Inside B" and calling super().
# - C inherits A and overrides display(), printing "Inside C" and calling super().
# - D inherits B and C and overrides display(), printing "Inside D" and calling super().
# Create an object of D and call display().
    
        

# class A:
#     def display(self):
#         print("Inside A")


# class B(A):
#     def display(self):
#         print("Inside B")
#         super().display()

# class C(A):
#     def display(self):
#         print("Inside C")
#         super().display()

# class D(B,C):
#     def display(self):
#         print("Inside D")
#         super().display()

# d = D()
# d.display()


# Create a class named Number.

# Requirements:
# 1. Create a constructor accepting one number.
# 2. Store it using self.
# 3. Define __add__() to add two Number objects.
# 4. Return a new Number object containing the sum.
# 5. Define a display() method.
# 6. Create two objects:

# class Number:
#     def __init__(self,num):
#         self.num = num

#     def __add__(self,other):
#         return Number(
#             self.num + other.num
#         )
#     def display(self):
#         print(f"Addition : {self.num}")

# n = Number(50)
# n2 = Number(30)
# n3 = n + n2

# n3.display()


# Create a class Number and implement subtraction using operator overloading.

# Requirements:
# 1. Constructor accepts one number.
# 2. Implement __sub__().
# 3. Return a new Number object containing the difference.
# 4. Implement display().
# 5. Create two objects with values 100 and 40.
# 6. Subtract them and display the result.
# Expected output:


# class Number:
#     def __init__(self,num):
#         self.num = num

#     def __sub__(self, other):
#         return Number(
#             self.num - other.num
#         )

#     def display(self):
#         print(f"Subtraction: {self.num}")

# n = Number(100)
# n2 = Number(40)

# n3 = n - n2
# n3.display()


# 1. Create a class named Employee.
# 2. Create a constructor accepting employee name and salary.
# 3. Store salary as a private attribute.
# 4. Create set_salary() to update salary.
# 5. Accept only salary greater than zero.
# 6. Create get_salary() to retrieve salary.
# 7. Create an object and test both valid and invalid salary updates.
# Expected behaviour:

# class Employee:
#     def __init__(self,name,salary):
#         self.name = name
#         self.__salary = salary
#         print(f"Employee: {self.name}")

#     def set_salary(self,amt):
#         if amt > 0:
#             self.__salary = amt
#             print("salary updated")
#         else:
#             print("Invalid salary")

#     def get_salary(self):
#         return self.__salary


# e = Employee("Prithviraj",50000)
# print(f"salary : {e.get_salary()}")

# e.set_salary(-2000)
# e.set_salary(60000)
# print(f"salary: {e.get_salary()}")


# class ElectricityBill:
#     def __init__(self,units):
#         self.units = units
#         print(f"Units consumed : {self.units}")

#     def calculate_bill(self):
#         if self.units <= 100:
#             return self.units * 2

#         elif self.units <= 200:
#             slab1 = 100 * 2
#             slab2 = (self.units - 100) * 3 
#             total = slab1 + slab2
#             return total

#         else:
#             slab1 = 100 * 2
#             slab2 = 100 * 3
#             slab3 = (self.units - 200) * 5
#             total = slab1 + slab2 + slab3
#             return total


# e = ElectricityBill(250)
# print(f"Electricity bill : {e.calculate_bill()}")


# Create two classes:

# Class 1: Student

# - Constructor accepts name and roll_no.

# Class 2: College
# - Constructor creates an empty list called students.
# - Create an add_student() method that accepts a Student object and adds it to the list.
# - Create a display_students() method that displays every student's name and roll number.
# Create two Student objects:

# class Student:
#     def __init__(self,name,roll_no):
#         self.name = name
#         self.roll_no = roll_no

# class College:
#     def __init__(self):
#         self.students = []

#     def add_student(self,stud):
#         self.students.append(stud)

#     def display_students(self):
#         for i in self.students:
#             print(f"Name : {i.name} \nRoll no : {i.roll_no}")

# s = Student("Prithviraj",42)
# s2 = Student("Aryan",43)
# c = College()
# c.add_student(s)
# c.add_student(s2)
# c.display_students()




# Class 1: PaymentProcessor
# - Create a method process_payment(amount).
# - It should print the amount being processed.
# Class 2: ShoppingCart
# - Create a constructor that creates a PaymentProcessor object.
# - Create a method checkout(amount).
# - Delegate payment processing to the PaymentProcessor object.
# Create a ShoppingCart object and call


# class PaymentProcessor:
#     def process_payment(self,amt):
#         self.amount = amt
#         print(f"{self.amount} is being processed")

# class ShoppingCart:
#     def __init__(self):
#         self.process = PaymentProcessor()

#     def checkout(self,amt):
#         self.process.process_payment(amt)
#         print("Payment successful")

# sc = ShoppingCart()
# sc.checkout(5000)


# Class 1: Battery
# - Create a method show_battery().
# - Print "Battery is providing power".
# Class 2: Mobile
# - Create a constructor.
# - Create a Battery object inside the constructor.
# - Create a method start_mobile().
# - Call the Battery object's method from start_mobile().
# - Print "Mobile is switched on".
# Create one Mobile object and call start_mobile().

# class Battery:
#     def show_battery(self):
#         print("Battery is providing Power")

# class Mobile:
#     def __init__(self):
#         self.battery = Battery()

#     def start_mobile(self):
#         self.battery.show_battery()
#         print("Mobile is switched on")

# m = Mobile()
# m.start_mobile()


# class Address:
#     def __init__(self,city,state):
#         self.city = city
#         self.state = state

# class Student:
#     def __init__(self,name,roll_no,city,state):
#         self.name = name
#         self.roll_no = roll_no
#         self.address = Address(city,state)

#     def display_student(self):
#         print(f"Name : {self.name} \nRoll no : {self.roll_no} \nCity : {self.address.city} \nState : {self.address.state}")
#         print()

# class ReportPrinter:

#     def print_report(self,students):
#         self.stud = students
#         print("College student report:\n")
#         for i in self.stud:
#             i.display_student()
        
    
# class College:
#     def __init__(self):
#         self.students = []

#     def add_student(self,stud):
#         self.students.append(stud)

#     def display_all_students(self):
#         self.report = ReportPrinter()
#         self.report.print_report(self.students)

# s1 = Student("Rahul", 101, "Pune", "Maharashtra")
# s2 = Student("Priya", 102, "Mumbai", "Maharashtra")

# # Creating College object
# c = College()

# # Adding students
# c.add_student(s1)
# c.add_student(s2)

# # Displaying report
# c.display_all_students()


# num = input("Enter aa number: ")

# try:
#     result = 100 / int(num)
#     print(result)

# except ZeroDivisionError:
#     print("Cannot divide by zero")

# except ValueError:
#     print("Invalid input")

# finally:
#     print("program end")





# 1. Accept the user's age.
# 2. Convert it into an integer.
# 3. If age is less than 18, raise a ValueError with the message "Age must be 18 or above".
# 4. If age is 18 or above, display "Eligible".
# 5. Handle ValueError using except.
# 6. Use finally to display "Verification completed".
# Expected behaviour:

# age = input("Enter your age: ")

# try:
#     if int(age) < 18:
#         raise ValueError("Age must be 18 or above")

# except ValueError as e:
#     print(e)

# else:
#     print("Eligible")

# finally:
#     print("Verification completed")





# Write a program using nested try-except:
# 1. Accept a number from the user.
# 2. Convert it into an integer inside the outer try block.
# 3. Inside the inner try block, divide 100 by that number.
# 4. Handle ZeroDivisionError in the inner except block.
# 5. Handle ValueError in the outer except block.
# 6. Add a finally block that prints "Program completed".
# Expected behaviour:

# try:
#     num = input("Enter a number: ")

#     try:
#         res = 100 / int(num)
#     except ZeroDivisionError:
#         print("Cannot divide by zero")
#     else:
#         print(res)

# except ValueError:
#     print("INvalid input")

# finally:
#     print("program completed")




# import random as r

# l = ["a","b","c","d","e"]
# print(f"selected student : {r.choice(l)}")

# print(f"Random integer : {r.randint(1,100)}")

# from datetime import date, datetime, timedelta

# print(date.today())
# print(datetime.now())
# print(date.today() + timedelta(days=10))


# class MathOperations:
#     @staticmethod
#     def square(num):
#         return num**2

#     @staticmethod
#     def cube(num):
#         return num**3
    
# print(MathOperations.square(5))
# print(MathOperations.cube(5))


# class Employee:
#     company = "ABC Ltd"

#     def __init__(self,name):
#         self.name = name

#     @classmethod
#     def change_company(cls,c_name):
#         cls.company = c_name

#     def display(self):
#         print(f"Employee : {self.name}")
#         print(f"Company : {self.company}")
#         print()

# e = Employee("Prithviraj")
# e1 = Employee("Aryan")

# Employee.change_company("XYZ ltd")
# e.display()
# e1.display()


# from threading import Thread
# from time import sleep

# def numbers():
#     for i in range(1,6):
#         print(i)
#         sleep(1)

# t = Thread(target=numbers)
# t.start()
# t.join()

# print("Main thread ends")


# from threading import Thread
# from time import sleep
# def odd():
#     for i in range(1,11,2):
#         print(i)
#         sleep(1)
    
# def even():
#     for i in range(2,11,2):
#         print(i)
#         sleep(1)

# t = Thread(target=even)
# t2 = Thread(target=odd)

# t.start()
# t2.start()

# t.join()
# t2.join()

# print("Number generation completed")



# import threading 
# lock = threading.Lock()
# balanace = 1000
# class Transaction:
    

#     def deposit(self):
#         global balanace 
#         for i in range(5):
#             lock.acquire()
#             balanace += 500
#             lock.release()

#     def withdraw(self):
#         global balanace 
#         for i in range(5):
#             lock.acquire()
#             balanace -= 200
#             lock.release()

# t = Transaction()

# t1 = threading.Thread(target=t.deposit)
# t2 = threading.Thread(target=t.withdraw)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("Final balanace = ", balanace)

import random as r
from datetime import datetime

class Customer:
   

    def __init__(self,name,email,mob):
        self.name = name
        self.email = email
        self.mob = mob

    def display_customer(self):
        print("Customer details :")
        print(f"Name : {self.name}")
        print(f"email : {self.email}")
        print(f"mobile no : {self.mob}")

class Product:
    def __init__(self,product_id, product_name):
        self.prodid = product_id
        self.prodnm = product_name
        

    def display_product(self):
        print("Product details :")
        print(f"Id : {self.prodid}")
        print(f"Product name : {self.prodnm}")
        print(f"Price: {self.get_price()}")

    def set_price(self,price):
        try:
            if price > 0:
                self.__price = price
            else: 
                raise ValueError("Invalid price")
        except Exception as e:
            print("Error :",e)

    def get_price(self):
        try:
            return self.__price
        except ValueError:
            print("Amount is zero")


class ShoppingCart:
    def __init__(self,cust):
        self.cust = cust
        self.items = []
        self.final_price = 0

    def add_products(self,product):
        self.items.append(product)
        
    def calculate_total(self):
        total = 0
        for i in self.items:
            total += i.get_price()

        if total > 2000:
            discount = total * 0.10
        else:
            discount = 0
        self.final_price = total - discount
        print("Total is :", total)
        print("Final price is : ",self.final_price)
        # return self.final_price


class PaymentProcessor:
    def make_payment(self,cart):
        price = cart.final_price
        try:
            if price > 0 :
                print("Payment successful!")
            else:
                raise ValueError("Invalid amount")
        except ValueError as e:
            print("Error:",e)

        finally:
            print("Payment process completed")

class Order: 
    total_orders = 0
    @staticmethod
    def shop_name():
        print("Welcome to ShopSmart!")

    def gen_id(self):
        id = r.randint(100000,999999)
        return id
    
    def get_order_time(self):
        time_stamp = datetime.now()
        print(time_stamp)

    @classmethod
    def increment_orders(cls):
        cls.total_orders += 1

    
o = Order()
o.shop_name()
o.gen_id()
o.get_order_time()
o.increment_orders()
o.increment_orders()
print("Total orders :",o.total_orders)

c1 = Customer("Prithvi","p@gmail.com",7776882225)
c2 = Customer("Aryan","a@gmail.com",7776882220)

p1 = Product(1,"Mouse")
p1.set_price(500)
p2 = Product(2,"keyboard")
p2.set_price(1500)

c1.display_customer()
print()
c2.display_customer()

print()

p1.display_product()

print()
p2.display_product()

cart = ShoppingCart(c1)

cart.add_products(p1)
cart.add_products(p2)
print()
cart.calculate_total()
payment = PaymentProcessor()
payment.make_payment(cart)
