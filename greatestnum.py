# a1=int(input("enter number 1:"))
# a2=int(input("enter number 2:"))
# a3=int(input("enter number 3:"))
# a4=int(input("enter number 4:"))
# if(a1>a2 and a1>a3 and a1>a4):
#     print("greatest number is:",a1)
# elif(a2>a1 and a2>a3 and a2>a4):
#     print("greatest number is:",a2)        
# elif(a3>a1 and a3>a2 and a2>a4):
#     print("greatest number is:",a3)        
# elif(a4>a1 and a4>a3 and a4>a2):
#     print("greatest number is:",a4)        


# mark1=int(input("enter mark1:"))
# mark2=int(input("enter mark2:"))
# mark3=int(input("enter mark3:"))
# #check for total percentage
# total_percentage=(100*(mark1+mark2+mark3))/300
# if(total_percentage>=40 and mark1>=35 and mark2>=35 and mark3>=35):
#     print("you are passed")
# else:
#     print("you are failed ,please try again")    



# username=input("enter username:")
# if(len(username)<=10):
#     print("your username contain less than 10 character")
# else:
#     print("your username contain more than 10 character")    


# name=["rajnish","manish","krish","aadi"]
# s=input("enter your name:")
# if(s in name):
#     print("your name in the list")
# else:
#     print("your name is not in the list")  


marks=int(input("enter your marks:"))
if(marks<100 and marks>90):
      grade="excellent"
elif(marks<90 and marks>80):
    grade="A"      
elif(marks<80 and marks>70):
    grade="B"      
elif(marks<70 and marks>60):
    grade="C"      
elif(marks<60 and marks>50):
    grade="D"      
elif(marks<50 and marks>40):
    grade="E"      
elif(marks<40 and marks>30):
    grade="F"  
print("your grade is ",grade)        