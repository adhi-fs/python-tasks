# 1
# x=int(input("Enter a no:"))
# if x % 2 == 0:
#     print("even")
# else:
#     print("odd")


# 2
# x=int(input("enter a no:"))
# if x > 0:
#     print("Positive")
# elif x < 0:
#     print("Negative")
# else:
#     print("Zero")


# 3
# x=9
# y=7
# z=5

# if x >= y and x >= z:
#     print("x is greater")
# elif y >= z and y >= x:
#     print("y is greater")
# else:
#     print("c is greater")


# 4
# amount=float(input("Enter the amount:"))

# if amount >= 5000:
#     discount=amount*0.20
# elif amount >= 3000:
#     discount=amount*0.10
# else:
#     discount=0
    
# amount=amount-discount

# print("Discount is", discount)
# print("Amount is",amount) 


# 5
# n=int(input("enter a no:"))
# if n % 2 == 0 and n % 5 == 0:
#     print("It is even and divisible by 5")
# else:
#     print("It is either odd or not divisible by 5")


# 6
# name=input("Enter ur name:")
# def greet(name):
#     print("Hello, " + name + "!")
    
# greet(name)


# 7
# def sum(a,b):
#     return f"sum is  {a+b}"
# a=int(input("enter a no:"))
# b=int(input("enter a no:"))
# print(sum(a,b))

# 8
# def max(a, b):
#     if a > b:
#         return f"{a} is greater"
#     else:
#         return f"{b} is greater"

# a = 2
# b = 1

# print(max(a, b))


# 9
# char=input("enter a character:")
# if char in 'a e i o u':
#     print("vowel")
# else:
#     print('consonant')

# 10
# char=input("enter a cahracter:")
# if char.isupper():
#     print("Uppercase")
# elif char.islower():
#     print("Lowercase")

# 11
# char=input("enter a cahracter:")
# if char.isdigit():
#     print("Digit")
# else:
#     print("Not  a digit")

# 12
# string=input("Enter a string:")
# char=input("enter a character:")

# if string.startswith(char):
#     print("starts with", char)
# else:
#     print("Doesnot starts with", char)

# 13
# list=[1,2,3,4,5,4,5,4]
# print(list.count(4))

# 14
# a=15
# b=2
# sum=a+b
# if sum>=15 and sum<=20:
#     print(20)
# else:
#     print(sum)

# 15
# n=int(input("enter a num:"))
# for i in range(1,11):
#     print(f"{n} * {i} = {n*i}")

# 16
# prev=0
# for current in range(10):
#     print(f"current: {current}\t previous: {prev} sum: {current+prev}")
#     prev=current

# 17
# sum=0
# for i in range(51):
#     sum+=i
# print(sum)

# 18
# num=int(input("Enter a no:"))
# count=0

# while num>0:
#     count+=1
#     num//=10
# print("Digits:",count)


# 19
# for i in range(1,21):
    
#     if i == 10:
#         continue
    
    
#     if i % 2 == 0:
#         print(i)
        
        
# 20
# total=0

# while True:
#     n=int(input("Enter a no:"))
    
#     if n<0:
#         break
    
#     total+=n
    
# print("sum is", total)


# 21
# n=3
# for i in range(1,6):
#     if ( n * i ) % 4 == 0:
#         continue
    
#     print(f"{n} * {i} = {n * i}")


# 22
# words=[]
# while True:
#     word=input("Enter a word:")
#     if word == "stop":
#         break
#     words.append(word)
# for w in words[::-1]:
#     print(w)
    
    
# 23
# import random

# while True:
#     n=random.randint(1,100)
#     print(n)
    
#     if n%5 == 0 and n%7 == 0:
#         break
    
# 24
# sum=0
# while True:
#     num=int(input("Enter a number:"))
#     if num == 0:
#         break
    
#     if num == 7:
#         continue
    
#     sum+=num
    
# print(sum)
    
# 25    
# import random
# import math

# while True:
#     n=random.randint(1,100)
#     root=int(math.sqrt(n))
    
#     if root * root == n:
#         print("square root is:",root)
#         print("number is:",n)
#         break

# 26
# string=input("enter a string")

# for i in string:
#     if i == " ":
#         continue
    
#     if i.lower() in "aeiou":
#         print(i)

# 27
# import random
# count=0
# while True:
#     n=random.randint(1,6)
#     count+=1
    
#     if n==6:
#         break
    
# print("Rolls needed:",n)

# 28
# import string
# for i in string.ascii_uppercase:
#     print(i)


# 29
# text="apple orange apple banana orange apple"
# words=text.split()
# result={}

# for ch in words:
#     result[ch]=result.get(ch,0)+1
    
# print(result)

# 30
# while True:
#     n=int(input("enter a number:"))
    
#     if n == 0:
#         break

# 31
# string="I am Adhii"
# count=0
# for i in string:
    
#     if i == " ":
#         continue
    
#     count+=1
    
# print(count)

# 32
# class BankAccount:
#     def __init__(self,owner,balance=0):
#         self.owner=owner
#         self.balance=balance
        
#     def deposit(self,amount):
#         self.balance+=amount
        
#     def withdraw(self,amount):
#         if self.balance>=amount:
#             self.balance-=amount
#             return amount
#         return "Insufficient funds"
    
# acc=BankAccount("Alice",1000)

# acc.deposit(500)
# print("Balance:",acc.balance)

# print(acc.withdraw(1200))
# print("Balance:",acc.balance)

# print(acc.withdraw(500))
        
# 33
# list=[1,2,3]
# try:
#     index=int(input("Enter a no:"))
#     print(list[index])
# except IndexError:
#     print("Index out of range")

# 34
# class Task:
#     def __init__(self):
#         self.tasks=[]
        
#     def add_task(self,task_name):
#         self.tasks.append(task_name)
        
#     def remove_task(self,task_name):
#         if task_name in self.tasks:
#             self.tasks.remove(task_name)
#         else:
#             print("Task not found")  
            
#     def list_tasks(self):
#         if not self.tasks:
#             print("Tasks not found")
#         else:
#             for task in self.tasks:
#                 print(task)

# obj=Task()

# while True:
#     print("\n1.Add")
#     print("2.Remove")
#     print("3.View")
#     print("4.Exit")
    
#     choice = input("choice:")
    
#     if choice == "1":
#         obj.add_task(input("Add Task:"))
#     elif choice == "2":
#         obj.remove_task(input("Task: "))
#     elif choice == "3":
#         obj.list_tasks()
#     elif choice == "4":
#         break


# 35
# strings = ["123", "abc", "4567", "12a", "789"]

# count=0

# for s in strings:
#     if s.isdigit():
#         count+=1
        
# print(count)