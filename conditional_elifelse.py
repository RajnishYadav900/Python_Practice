a=input("enter your age:")
if(int(a)>=18):
    print("you are above the age of consent:")
    print("good for you")
elif(int(a)<0):
    print("you are entering an invalid negative age:")
elif(int(a)==0):
    print("you are entering 0 which is not valid")
else:
    print("you are below the age of consent")
print("end the program.")        
        