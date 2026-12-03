
import random
n=random.randint(1,100)
a=-1
guess=0
while(a!=n):
    a=int(input("enter the number:"))
    guess+=1
    if (a>n):
        print("lower number please:")
    else:
        print("higher number please:")
print(f"you have guess the number {n} correctly in {guess} attempts.")   

    
