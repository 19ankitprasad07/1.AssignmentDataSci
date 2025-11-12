"""
   Q1.  Explain with an example each when to use a for loop and a while loop.


   For loop is used for when we want to iterate through a iterable object
   or we want to traverse through a specific range


   While loop is used when we want to traverse till a specific condition is met
 
    
"""

#Example : for loop

l1=[0,1,2,3,4,5,6,7,9]

print("FOR LOOP EXAMPLE")
for i in l1:
    print(i,end=" ")

print()
#Example : while loop


print("WHILE LOOP EXAMPLE")
i=0
while (i<5):
    print(i,end=" ")
    i=i+1


print()
"""
   Q2. Write a python program to print the sum and product of the first 10 natural numbers
     using for and while loop.
   
   
   
"""

#Q2.ANS 1: using for loop

sum=0
for i in range(11):
    sum=sum+i

print("summation of first 10 natural numbers is (using for loop) :",sum)



#Q2.ANS 1: using while loop

sum=0
i=0
while(i<11):
    sum=sum+i
    i+=1

print("summation of 1st 10 natural number (using while loop is): ",sum)




"""
    

    Q3. Create a python program to compute the electricity bill for a household.

Q4. Create a list of numbers from 1 to 100. Use for loop and while loop to calculate the cube of each
number and if the cube of that number is divisible by 4 or 5 then append that number in a list and print
that list.
The per-unit charges in rupees are as follows: For the first 100 units, the user will be charged Rs. 4.5 per
unit, for the next 100 units, the user will be charged Rs. 6 per unit, and for the next 100 units, the user will
be charged Rs. 10 per unit, After 300 units and above the user will be charged Rs. 20 per unit.




"""



#Q3.ANS: 

unit=int(input("enter the unit customer have used :"))

bill=0

while(unit!=0):
    if(unit>300):
        t3=unit-300
        bill=bill+t3*20
        unit=unit-t3
    elif(unit>200):
        t2=unit-200
        bill=bill+t2*10
        unit=unit-t2
    elif(unit>100):
        t1=unit-100
        bill=bill+t1*6
        unit=unit-t1
    elif(unit>0):
        
        bill=bill+unit*4.5
        unit=unit-unit
    else:
        print("invalid input unit")

print("bill is ",bill)
    
    




"""

    Q4. Create a list of numbers from 1 to 100. Use for loop and while loop to calculate the cube of each
number and if the cube of that number is divisible by 4 or 5 then append that number in a list and print
that list.
    


"""



#Q4.ANS: 

l=list(range(1,101))
l1=[]

for i in l:
    if((i*i*i)%4==0 or (i*i*i)%5==0):
        l1.append(i)

print(l1)

i=1
while(i<101):

    if((i*i*i)%4==0 or (i*i*i)%5==0):
        l1.append(i)
    i+=1

print(l1)




"""

    Q5. Write a program to filter count vowels in the below-given string.
string = "I want to become a data scientist"



"""



# #Q5.ANS:


s="I want to become a data scientist"

count=0


for i in s:
    if (i=='a' or i=='e'or i=='i' or i=='o' or i=='u' or i=='A' or i=='E' or i=='I' or i=='O' or i=='U'):
        count+=1


print(count)