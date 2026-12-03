#multiplication table
# n=int(input("enter a nummber for multiplication table:"))
# for i in range(11):
#     print(f"{n}x{i}={n*i}")

# l=["rahil","ratan","sumit","bikky"]
# for name in l:
#     if(name.startswith("r")):
#         print("hello",name)
#         print(f"hello {name}")


#check number is prime or not
# n=int(input("enter a number:"))
# for i in range(2,n):
#     if(n%i==0):
#         print("number is not prime")
#         break    
# else:
#     print("number is prime") 
    
    
#sum of first n natural number
# n=int(input("enter the number:"))
# i=1
# sum=0
# while(i<=n):
#     sum=sum+i
#     i+=1  
# print(sum)  


#factorial number
# n=int(input("enter number for factorial:"))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print(f"factorial:{fact}")


#star pattern 
# n=int(input("enter the number:"))
# for i in range(1,n+1):
#     print("*"*i)
    
    
    
# n=int(input("enter the number:"))
# for i in range(1,n+1):
#     print("  "*(n-i), "*"*(2*i-1), end=" \n")
#     # print("*"*(2*i-1),end=" ") 

  
  
n=int(input("enter the number:"))
for i in range(1,n+1):
    print(" "*(n-i),end=" ")
    print("*"*(2*i-1),end=" ")
    print(" ")
    
    