#multiplication table
'''n=int(input("enter a number:"))
for i in range(1,21):
    print(n,"x",i,"=",i*n)'''

#expense tracker
'''username=input("enter name:")
category=input("enter category:")
amount=int(input("enter amount spent:"))
print("*...............EXPENSE TRACKER.............*")
print("Name:",username.title())
print("Category:",category.title())
print(f"Amount spent on {category} is: RS.{amount}/-")'''


#calculator using functions
''' def add(a,b):
    print("addition:",a+b)
def sub(a,b):
    print("subtraction:",a-b)
def mul(a,b):
    print("multiplication:",a*b)
def div(a,b):
    print("division:",a//b)
a=int(input("enter a value:"))
b=int(input("enter b value:"))
add(a,b)
sub(a,b)
mul(a,b)
div(a,b)'''

#marks analyzer
'''n=int(input("enter the number of students:"))
m=[]
s=0
for i in range(1,n+1):
    inp=int(input(f"enter marks of {1} student:"))
    m.append(inp)
    #s+=inp
print("           The marks of the students are           ")
for i in range(len(m)):
    print(f"The marks of student {i} is:{m[i]}")
print("The highrst marks are :",max(m))
print("The lowest marks are:",min(m))
print("The total marks are:",sum(m))#sum(m)
print("The average marks of students are:",s/(len(m)))'''

