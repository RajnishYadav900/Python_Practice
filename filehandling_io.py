# #read the file
# f=open("mohan.txt")
# data=f.read()
# print(data)
# f.close()     

# #write the file
# s="hey rajnish you are amazing man!" 
# f=open("myfile.txt","w")
# f.write(s)
# f.close()

#read in a list mode
# f=open("mohan.txt")
# lines=f.readlines()
# print(lines,type(lines))
# f.close()

# f=open("mohan.txt")
# content=f.read()
# print(content)
# if ("johnny" in content):
#     print("johnny rhymes is present in the file:")
# else:
#     print("johnny johnny rhymes is not present in the file:")
# f.close() 


# renamed a file
with open("mohan.txt") as f:
    content=f.read()
with open("aadi.txt","w") as f:
    f.write(content)       
    
    
