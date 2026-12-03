# def factorial(n):
#     if(n==1 or n==0):
#         return 1
#     return n*factorial(n-1)
# n=int(input("enter a number:"))
# print(f"factorial of {n} is:",factorial(n))    


# def sum(n):
#     if(n==1):
#         return 1
#     return sum(n-1)+n

# n=int(input("enter number:"))
# print(sum(n))
# print(sum(n))
# print(sum(n))
# print(sum(n))


#star pattern 
def pattern(n):
    if(n==0):
        return n
    print("*"*n)
    pattern(n-1)
pattern(3)    
    



    