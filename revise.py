# r="hello world"
# index=r.find("llo")
# print(index)
# replace_string=r.replace("world","Rajnish")
# print(replace_string)
# print("its me rajnish \nfrom janakpur")

# name=input("enter your name bro,")
# print(f"good morning bro,{name}")



#conditional statement
# a=int(input("enter your age:"))
# if(a%2==0):
#     print("you enter even number")
# if (a>=18):
#     print("you are eligible for driving liscense.")
# elif(a<0):
#     print(" age cant be negative number.")
# elif(a==0):
#     print("invalid age.")
# else:
#     print("you are young.")       

# mark1=int(input("enter mark1:"))         
# mark2=int(input("enter mark2:"))         
# mark3=int(input("enter mark3:"))  
# total_percentage=(100*(mark1+mark2+mark3)/300)
# if total_percentage>=40:
#     print("you are passed.")

# print("you are fail,please try again.")           
    
# s="sushila"
# for i in s:
#     print(i,end=" ") 
# else:
#     print("\ndone")   

# i=1
# while i<=10:
#     if (i==8):
#         break
#     print(i,end=" ")
#     i+=1    
    
    
# for i in range(50):
#     if i==15:
#         continue
#     print(i,end=" ")    


# n=int(input("enter the number for table:"))
# for i in range(1,11):
#     print(f"{n}x{i}={n*i}")

# n=int(input("enter a number:"))
# for i in range(2,n):
#     if(n%i==0):
#         print("number is not prime")
#         break
# else:
#     print("number is prime.")


# n=int(input("enter the number for factorial:"))
# product=1
# for i in range(1,n+1):
#     product=product*i
# print(f"factorial of {n} is {product}")  

# n=int(input("enter the number:"))
# for i in range(1,n+1):
#       print("*"*i,end=" ")
#       print(" ")  


# n=int(input("enter the number:"))
# for i in range(1,n+1):
#     print(" "*(n-i),end=" ")
#     print("*"*(2*i-1),end=" ")
#     print(" ")
    

# function is a group of statement performing a specific tasks.
# def avg():
#     a=int(input("enter number1:"))
#     b=int(input("enter number2:"))
#     c=int(input("enter number3:"))
#     average=(a+b+c)/3
#     print("average number is:",average)
    
# avg()
# print("thank you!!")
# avg()
# print("end of the program:") 


# def goodDay(name,ending):
#     print("Good day,"+name)
#     print(ending)
# goodDay("rajnish","thank you!")    
# goodDay("janunika","thank you!")    
# goodDay("ritesh","thank you!")    

#recursion means function calling itself until a condition is met(base case). 
# def list_sum(list):
#     the_sum=0
#     for i in list:
#         the_sum=the_sum+i
#     return the_sum     
# print(list_sum([1,3,5,7,9]))  


# def factorial(num):
#     if num==0 or num==1:
#         return 1
#     return num*factorial(num-1) 
# num=int(input("enter the number for factorial."))
# # print("factorial of", num, "is", factorial(num))
# print(f"factorial of {num} is",factorial(num))   


# def fact(n):
#     assert n>=0,"factorial not defined negative number." 
#     if n<2:
#         return 1
#     return n*fact(n-1)
# print("factoral is",fact(4)) 


# #fibonacci series
# def fib(n):
#     if n<=0:
#         return 0
#     if n==1:
#         return 1
#     else:
#         return fib(n-1)+fib(n-2)
# print(fib(10))      

# def greatest(a,b,c):
#     if a>b and a>c:
#         return a
#     elif b>a and b>c:
#         return b
#     elif c>b and c>a:
#         return c
# a=3
# b=1
# c=9
# print("greatest number:",greatest(a,b,c))    

# def sum(n):
#     if (n==1):
#         return 1
#     return sum(n-1)+n
# print(sum(5))



# def pattern(n):
#     if n==0:
#         return 0
#     print("*"*n)
#     pattern(n-1)
# pattern(5)


# def pattern(n):
#     if n==0:
#         return 0
#     for i in range(1,n+1):
#         print("*"*i)
# pattern(5)             


# def rem(l,word):
#     n=[]
#     for item in l:
#         if not (item==word):
#             n.append(item.strip(word))
#         return n
# l=["harry","rohan","shubham","an"]
# print(rem(l,"an"))        


#class and object
# class defined what an object should look like. object create based on class.
# class employee:
#     language="python" #class attribute
#     salary=1000000
# rajnish=employee()
# rajnish.name="rajnish" #object attribute
# print(rajnish.name,rajnish.language,rajnish.salary)  
# manish=employee()
# manish.name="krish"
# manish.salary=50000000
# print(manish.name,manish.language,manish.salary)  


# class person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# p=person("rajnish",20)
# print(p.name)
# print(p.age)        


# class employee:
#     # language="python"
#     # salary=10000000
#     def __init__(self,language,salary):
#         self.language=language
#         self.salary=salary
        
#     def getinfo(self):
#         print(f"the language is {self.language},the salary is {self.salary}")
#     @staticmethod
#     def greet(self):
#         print("good morning!")
# e=employee("python",5000000)  
# e.getinfo()
        
        
# class person:
#     def __init__(self,name,age):
#          self.name=name
#          self.age=age
#     def __str__(self):
#          return f"{self.name} {self.age}"     
# per=person("aadi",3)
# print(per)         


# class calculator: 
#     def __init__(self,n):
#         self.n=n
#     def square(self):
#         print(f"the square is {self.n*self.n}")
#     def cube(self):
#         print(f"the cube is {self.n*self.n*self.n}")
#     def squareroot(self):
#         print(f"the square root is {self.n**1/2}")
#     @staticmethod
#     def hello():
#         print("hello there.")    
# a=calculator(2)
# a.square()
# a.cube()
# a.squareroot()                  


#inheritance:
# class person:
#     def __init__(self,fname,lname):
#         self.firstname=fname
#         self.lastname=lname
#     def printname(self):
#         print(self.firstname, self.lastname)
# x=person("rajnish","yadav")
# x.printname()     

# class student(person):
#     def __init__(self, fname, lname,year):
#         super().__init__(fname, lname)
#         self.graduationyear=year
#     def welcome(self):
#         print("welcome",self.firstname,self.lastname,"to the class of",self.graduationyear)  
# s=student("ritesh","yadav",2025)
# s.welcome()    


# class parent:
#     def show_parent(self):
#         print("this is parent class.")
# class child(parent):
#     def show_child(self):
#         print("this is a child class.")
# object=child()
# object.show_parent()
# object.show_child()                             

# class twoDvector:
#     def __init__(self,i,j):
#         self.i=i
#         self.j=j
#     def show(self):
#         print(f"the vector is {self.i}i + {self.j}j")
        
# class threeDvector(twoDvector):
#     def __init__(self, i, j,k):
#         super().__init__(i, j) 
#         self.k=k
#     def show(self):
#         print(f"the vector is {self.i}i + {self.j}j + {self.k}k") 
# a=twoDvector(1,2)
# a.show()
# b=threeDvector(2,3,4)
# b.show()                       

# class Animal:
#     pass
# class pets(Animal):
#     pass
# class Dog(pets):
#     @staticmethod
#     def bark():
#         print("bow bow!!")
# d=Dog()
# d.bark()  


#polymorphism : many form in programming it refers to method / functions / operators
# x="hello world"
# print(len(x)) 

# mytuple=("apple","banana","orange")
# print(len(mytuple))     


class vehicle:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
class car(vehicle):        
    def move(self):
        print("move!")
class Boat(vehicle): 
    def move(self):
        print("sail")           
class plane(vehicle): 
    def move(self):
        print("fly")
car1=car("tesla","t6high")
boat1=Boat("ibiza","touring 20")
plane1=plane("boeing","747")

for x in (car1,boat1,plane1):
    print(x.brand, x.model)
    x.move()                   