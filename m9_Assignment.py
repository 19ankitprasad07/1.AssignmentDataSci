"""
   
    Q1. Which keyword is used to create a function? Create a function to return a list of odd numbers in the
   range of 1 to 25.


   ans:  def key word is used to create a function




"""

#ans Q1:

def funcion1():
    l=[]
    for i in range(1,26):
        if(i%2!=0):
            l.append(i)
    return l


print(funcion1())



"""

    Q2. Why *args and **kwargs is used in some functions? Create a function each for *args and **kwargs
    to demonstrate their use.

     *args is used when we do not know the number of argument we want to pass in a function:
     mainly it is used to pass a variable length of argument


     **kwargs is used to pass a variable number of key value pair number of argument in a function

"""

#ans Q2:


#*args:



def test(*args):
    sum=0
    for i in args:
        sum=sum+i
    return sum


print("summation of two given number is: ",test(1,2))

print("summation of three given number is: ",test(1,2,3))



#**kwargs:
def test2(**kwargs):
    
    return kwargs

print(test2(a=1,b=2,c=3))




"""

   Q3. What is an iterator in python? Name the method used to initialise the iterator object and the method
used for iteration. Use these methods to print the first five elements of the given list [2, 4, 6, 8, 10, 12, 14,
16, 18, 20].



🧩 Q3. What is an iterator in Python?

An iterator in Python is an object that allows you to traverse (iterate) through all the elements of a sequence (like list, tuple, string, etc.) one element at a time, without needing to use indexing.

In simpler terms:

✅ An iterator is an object that remembers its position during iteration and returns the next element when requested.

⚙️ Two important methods used in iterators
Method	Purpose	Description
__iter__()	To initialize or return the iterator object itself	Called once when iteration begins
__next__()	To fetch the next element from the iterator	Called repeatedly until items are exhausted




⚠️ When iteration ends

If you call next(it) after the last element, Python raises:

StopIteration


This signals that the iterator is exhausted.

🔹 Simplified Explanation
Concept	Description
Iterable	Any object you can loop over (like list, tuple, string)
Iterator	Object returned by iter(), which produces elements one by one
Iteration process	Each call to next() returns the next item until StopIteration


An iterator in Python is an object that is used to iterate over an iterable, returning one element at a time.
The __iter__() method initializes the iterator object, and the __next__() method retrieves the next element from it.
When there are no more elements, StopIteration is raised.
"""




# # 🧠 Example:
# # Define a list
# numbers = [10, 20, 30]

# # Convert it into an iterator
# it = iter(numbers)       # calls numbers.__iter__()

# # Access elements one by one
# print(next(it))          # calls it.__next__() → 10
# print(next(it))          # → 20
# print(next(it))          # → 30

# """""
#    ✅ Output:

# 10
# 20
# 30
# """""



# # ✅ Example with for loop (behind the scenes)
# for i in [1, 2, 3]:
#     print(i)


# # Internally, Python does this:

# it = iter([1, 2, 3])
# while True:
#     try:
#         item = next(it)
#         print(item)
#     except StopIteration:
#         break

# # ✅ Final Short Answer (for written assignments):



#ans:Q2:


it=iter([2,4,6,8,10,12,14,16,18,20])
i=0
while(i<5):
    item=next(it)
    print(item)
    i=i+1



"""

🧩 Q4. What is a generator function in Python?

A generator function in Python is a special type of function that returns an iterator object, which can be used to generate values one at a time instead of returning them all at once.

In other words:

✅ A generator is like a “lazy iterator” — it produces values on the fly (when requested) instead of storing them in memory.

⚙️ Why yield keyword is used

The yield keyword is used inside a generator function instead of return.

When Python encounters yield, it:

Pauses the function’s execution.

Saves its current state (local variables, instruction pointer, etc.).

Returns the yielded value to the caller.

When next() is called again, it resumes execution right after the yield.

So, yield helps create an iterator automatically, without needing to define __iter__() or __next__() manually.

🧠 Example: A simple generator function
def my_generator():
    for i in range(1, 5):
        yield i  # pauses and returns value each time

# Using the generator
gen = my_generator()

print(next(gen))  # 1
print(next(gen))  # 2
print(next(gen))  # 3
print(next(gen))  # 4

✅ Output:
1
2
3
4


After the last value, if you call next(gen) again, you get:

StopIteration

⚡ Another Example (Generator for squares)
def square_numbers(n):
    for i in range(1, n+1):
        yield i * i

# Use the generator
for num in square_numbers(5):
    print(num)


✅ Output:

1
4
9
16
25

🧩 Difference between return and yield
Feature	return	yield
Function type	Normal function	Generator function
Execution	Ends the function completely	Pauses the function (can resume later)
Output	Returns a single value	Returns a generator object (sequence of values)
Memory usage	Stores all results at once	Produces one result at a time (memory-efficient)
✅ Final Short Answer (for written exam / assignment):

A generator function in Python is a function that returns an iterator and generates values one at a time using the yield keyword.
The yield keyword pauses the function and saves its state, resuming from the same point when the next value is requested.
Example:

def gen():
    for i in range(5):
        yield i



"""



"""

   Q5. Create a generator function for prime numbers less than 1000. Use the next() method to print the
first 20 prime numbers.




"""


#ans Q5:

def is_prime(n):
    if(n==0 or n==1):
        return False
    
    
    for i in range(2,n-1):
        if(n%i==0):
            return False
        
    return True


def gen():

    for i in range(1,21):
        if(is_prime(i)):
            yield i


p=gen()


count=1

while(count<=20):
    try:
         print(count,"  prime number is : ",next(p))
         count+=1
    except:
          StopIteration



"""
    
Q7. Write a List Comprehension to iterate through the given string: ‘pwskills’.
Expected output: ['p', 'w', 's', 'k', 'i', 'l', 'l', 's']


"""

#ans: Q7
l="pwskills"
print([i for i in l]) 



"""
   
    Q8. Write a python program to check whether a given number is Palindrome or not using a while loop.


"""


#ans:Q8

#method 1:
n=(input("enter a number: "))

if(n==n[::-1]):
    print("palindorm")
else:
    print("not palindrom")

#method2:

n=int(input("enter a number: "))
temp=n
rev=0
while(temp!=0):
    rev=rev*10+temp%10
    temp=temp//10      # /-->float divison   ,//-->integer division

if(n==rev):
    print("palindrom",n,"-->",rev)
else:
    print("not palindrom",n,"-->",rev)





"""

     Q9. Write a code to print odd numbers from 1 to 100 using list comprehension.
Note: Use a list comprehension to create a list from 1 to 100 and use another List comprehension to filter
out odd numbers.



"""


#ans Q9:

l1=[i for i in range(1,101)]
l2=[i for i in l1 if(i%2!=0)]

print(l2)

















