# print("hello")

#for single line comment
"""
for multiple line comment
"""

#variables are containers for storing values

#to take input from the user
# name = input("Enter your name: ")
# print("Hello", name)

"""here 'name' is the container for storing the data """


#type conversion:conerting from one data type to another
"""
1.Implicit type conversion - automatic  conversion done by python interpreter
2.Explicit type conversion - manual  conversion done by the programmer
"""
#implicit type conversion: 
# num1 = 10
# num2 = 20.5
# print(num1 + num2)

# #explicit type conversion
# num1 = 10
# num2 = "20"
# print(num1 + int(num2))

#operators and operands
"""
operands are the values that operators operate on
operators are the symbols that perform operations on operands
"""

# a = 10
# b = 20
# print(a + b)
"""here a and b are operand and + is the operators"""

#types of operators: 
# 1.Arithmetic operators
# 2.Comparison operators
# 3.Assignment operators
# 4.Logical operators
# 5.Bitwise operators
# 6.Membership operators
# 7.Identity operators

#1.Arithmatic operators: +,-,*,/,%,**,//
# a=10
# b=20
# print("sum:",a+b)
# print("sub:",a-b)
# print("mul:",a*b)
# print("div:",a/b)
# print("mod:",a%b)
# print("power:",a**b)
# print("floor division:",a//b)

#2.Comparison operators: ==, !=, >, <, >=, <=

# a = 10
# b = 20
# print(a == b)
# print(a != b)
# print(a > b)
# print(a < b)
# print(a >= b)
# print(a <= b)

#3.Logical operators: and, or, not
# a = 10
# b = 20
# print(a and b)
# print(a or b)
# print(not a)

#4.Assignment operators: =, +=, -=, *=, /=, %=, **=, //=

# a=10
# b=20
# a+=b
# print(a)
# a-=b
# print(a)
# a*=b
# print(a)
# a/=b
# print(a)
# a%=b
# print(a)
# a**=b
# print(a)
# a//=b
# print(a)


#5.Identity operators: is, is not

# a=10
# b=10
# print(a is b)
# print(a is not b)

#6.Membership operators: in, not in

# a=10
# print(a in [10,20,30])
# print(a not in [10,20,30])

#7.Bitwise operators: &, |, ^, ~, <<, >>

# a=10
# b=20
# print(a & b)
# print(a | b)
# print(a ^ b)
# print(~a)
# print(a << b)
# print(a >> b)

# #to get the binary number of a and b
# print(bin(a))
# print(bin(b))

#Conditional statment:
#types of conditional statement:
"""
1.if statement
2.if-else statement
3.if-elif-else statement
4.nested if statement
5.if-elif-else ladder
6.ternary operator

"""

#1.If the statement
# a=10
# if a>10:
#     print("the condition is true")
# print("the statement is false")

#2.If else statement
# marks = 80
# if marks>75:
#     print("give the mobile")
# else:   
#     print("dont give the mobile")

#3.If else if statement
# marks=int(input("enter the marks:"))
# if marks >=90:
#     print("you got the 'A+' ")
# elif marks>=80:
#     print("you got 'A' ")
# elif marks>=70:
#     print("you got 'B+' ")
# elif marks>=60:
#     print("you got 'B' ")
# elif marks>=50:
#     print("you got 'C+' ")    
# else:
#     print("you work hard ")

#Nested-if statement
# marks=90
# if marks>70:
#     print("you will have a trip")
#     if marks>89:
#         print("You will get phone")


#LOOPS
# 1.FOR LOOP:
#to print multiplication of the number:
# num=7
# for i in range(1,11):
#     print(num,"x",i,"=",num*i)

#2.WHILE LOOP
# n=7
# i=1
# while i<=10:
#     print(n,"x",i,"=",n*i)
#     i+=1

#3.WHILE TRUE:a infinite loop if not breaked
# while True:
#     print("hello")
#     break

#pattern 

# #4.Nested loops
# for i in range (1,3):
#     for j in range (1,5):
#         print(j,end=" ")
#     print()
#     print(i)

"""
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5
"""   
# for i in range (1,6):
#     for j in range (1,i+1):
#         print(j,end=" ")
#     print()

"""
1 2 3 4 5
1 2 3 4
1 2 3
1 2
1
"""
# for i in range(1,6):
#     for j in range (1,6-i+1):
#         print(j,end=" ")
#     print()

"""
* * * * *
* * * *
* * *
* *
*"""
# for i in range(1,6):
#     for j in range (1,6-i+1):
#         print("*",end=" ")
#     print()

"""
* 
* *
* * *
* * * *
* * * * *
"""
# for i in range(1,6):
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()

"""
1 1 1 1 1
2 2 2 2
3 3 3
4 4 
5
"""
# for i in range(1,6):
#     for j in range(1,6-i+1):
#         print(i,end=" ")
#     print()

"""
     1
    1 2
   1 2 3
  1 2 3 4
 1 2 3 4 5
"""
# for i in range(1,6):
#     for j in range(1,6-i+1):
#         print(" ",end="")
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()

"""
        *
      * *
    * * *
  * * * *
* * * * *
"""
# for i in range(1,6):
#     for j in range(5,i,-1):
#         print(" ",end=" ")
#     for k in range(i):
#         print("*",end=" ")
#     print()

"""
1
21
321
4321
54321
"""
# for i in range(1,6):
#     for j in range(i,0,-1):
#         print(j,end=" ")
#     print()

"""
* 
* * 
* * * 
* * * *
* * * * *
* * * * 
* * * 
* * 
* 
"""

# for i in range(1,6):
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()
# for i in range(1,5):
#     for j in range(1,5-i+1):
#         print("*",end=" ")
#     print()

"""
1 
2 4 
3 6 9 
4 8 12 16 
5 10 15 20 25 
6 12 18 24 30 36 
7 14 21 28 35 42 49 
8 16 24 32 40 48 56 64 

"""
# for i in range(1,9):
#     for j in range(1,i+1):
#         print(i*j,end=" ")
#     print()


#FOR LOOP WITH CONDITIONAL STATEMENTS:
# for i in range(1,101):
#     if (i%8==0):
#         print(i)


#break statement:used to terminate the loop immediately
# for i in range (1,11):
#     if i==5:
#         break
#     print(i)

#continue statement:used to skip the particular loop
# for i in range(1,11):
#     if i==3:
#         continue
#     print(i)

#sum of all even number upto 50
# sum=0
# for i in range(1,51):
#     if i%2==0:
#         sum+=i
# print(sum)

#write first 20 numbers and their squares
# for i in range(1,21):
#     print(i,":",i*i)

# for i in range(1,21):
#     sq=i**2
#     print(i," : ",sq)

#To find the sum of first odd numbers using while loop
# sum=0
# n=1
# while(n<=10):
#     if(n%2!=0):
#         sum+=n
#     n+=1
# print(sum)

#check if the number is divisible by 8 and 12 upto 100
# for i in range (1,101):
#     if i%8==0 and i%12==0:
#         print(i)


##String manipulation
# a="hello world"
# print(a)
# print(type(a))
# print(len(a))
# print(a.count("o"))
# print(a.lower())
# print(a.upper())
# print(a.capitalize())
# print(a.find("l"))
# print(a.center(6,"*"))
# print(a.index("o"))

# name="Aditi"
# b="My name is {}" 
# print(b.format(name))

#string function

#1.isalnum:returns if all the characters are alpha or numeric
"""
ex:
a='hello'
b='123456'
c='hello123'
d='hello 123'//not alpha numeric since there is space
e=''//not alpha numeric
f='1.234'//not alpha numeric since they have decimal

"""

#2.isalpha:Returns true if all the characters are alphabet
"""
ex:
a='hello'//this is isalpha
b='123456'//not is isalpha
c='hello123'//not isalpha
d='hello 123'//not isalpha since it is alphanumeric
e=''//not isalpha 
f='1.234'//not isalpha since they have decimal

"""
#3.isdecimal:Returns true if all characters in the string are decimals
"""
ex:
a='hello'//not is isdecimal
b='123456'//this is isdecimal
c='hello123'//not isdecimal
d='hello 123'//not isdecimal since it is alphanumeric
e=''//not isdecimal
f='1.234'//is not  isdecimal since they have it counts dot(.) as a symbol

"""
#4.returns if all the characters in the strings are digits

"""
ex:
a='hello'//not is isdigit
b='123456'//this is isdigit
c='hello123'//not isdigit
d='hello 123'//not isdigit since it is alphabet ,space,numbers
e=''//not isdigit
f='1.234'//is not  isdigit since they have it counts dot(.) as a symbol

"""
#isnumeric:returns true if all the characters in the string are numeric

#islower:checks if the string is lower case or not
"""
ex:
a="hello"
print(a.islower())//true

b="123hello"
print(b.islower())//True

c="123Hello"
print(c.islower())//False
"""

#isupper():checks if all the characters in the string is in upeer case 
"""
ex:
a="hello"
print(a.isupper())//False
b="HELLO"
print(b.isupper())//True
"""
#isspace:Returns true if all the characters in the string are whitespace
"""
ex:
a=' '
print(a.isspace())//False
b='Hello 123'
print(b.isspace())//True

"""
#istitle:checks id the first character of the string is capital
"""
ex:
a="Anushka And Akanksha"
print(a.istitle())//true

b="Anushka and Akanksha"
print(b.istitle())//False

"""
#endswith():returns true if the string ends with the specified value
# a="Harry Potter"
# print(a.endswith("r"))
#True

#startswith():Returns true if the string starts with specifieed value
# a="Harry Potter"
# print(a.startswith("H"))
# #True

#swapcase():Swaps cases,lower cases becomes upper case and upper case become lower case
# a="Harry Potter"
# print(a.swapcase())
# hARRY pOTTER

#strip():returns the trimmed version of the string
# a="   Harry Potter    "
# print(a)#   Harry Potter  
# print(a.strip())
# #Harry Potter

# a="********Harry Potter.........    "
# print(a.strip("*, , ."))
# #Harry Potter

#split():splits the string at the specified separator,and returns a list

# a="#OOFD#BRB#OMW#TB"
# print(a.split("#"))
# #['', 'OOFD', 'BRB', 'OMW', 'TB']

# b="Hello,My Name is john,I leave in banglore"
# print(b.split(","))
# ['Hello', 'My Name is john', 'I leave in banglore']

#ljust():returns the left justified version of the string
# a="Harry Potter"
# #x=a.ljust(20)
# #print(x,"is my fav movie")
# # Harry Potter         is my fav movie
# y=a.ljust(16,"*")
# print(y,"is my fav movie")
# #Harry Potter**** is my fav movie

#rjust():returns the right justified version of the string
# a="Harry Potter"
# x=a.rjust(20)
# print(x, "is my favourite movie")
# #        Harry Potter is my favourite movie

#replace():returns a string where a specified value is replaced with a specified value
# a="my name is john"
# print(a.replace("john","lisa"))
# #my name is lisa

#rindex():returns the last index of the specified value
# a="hello world"
# print(a.rindex("o"))
# #7

#rfind():returns the last index of the specified value,if not found returns -1
# a="hello world"
# print(a.rfind("o"))
# #7

#what is the difference between rindex and rfind?
#The difference between rindex and rfind is that rindex raises a ValueError if the specified value is not found in the string, while rfind returns -1 if the specified value is not found.
#ex:
# a="hello world"
# print(a.rindex("x"))
# #ValueError: substring not found
# print(a.rfind("x"))
# # -1


#slicing of strings
# a="Harry Potter and the Goblet of fire"
# print(a)
# print(a[0:5])
# #Harry Potter and the Goblet of fire
# # Harry 
# print(a[:5])
# print(a[:-5])
"""
Harry
Harry Potter and the Goblet of
"""
# b="123456789"
# # print(b[: : 2])#13579
# print(b[::-1])
# #987654321

##problem solving

#fibonacci series upto 10 numbers
#0,1,1,2,3,5,8..:sum of the first 2 previous number
# a=0
# b=1
# num=int(input("enter the number:"))
# for i in range(2,num):
#     c=a+b
#     a=b
#     b=c
#     print(c)

#prime number:number that divides itself and 1
# num=int(input("enter the number:"))
# if num<=1:
#     print("not an prime number")
# else:
#     for i in range(2,num):
#         if(num%i==0):
#             print("not an prime number")
#             break
#         else:
#             print("it is an prime number")

# a="OOTD.YOLO.ASAP.BRB.GTG.OTW"
# #WAP to separate the following string into coma(,)separated values
# # print(a.replace(".",","))
# #OOTD,YOLO,ASAP,BRB,GTG,OTW

# #WAP to sort strings alphabetically in python
# a=input("enter the string:")
# b=(sorted(a))
# print(b)
# #enter the string: hello
# #['e', 'h', 'l', 'l', 'o']



# #wap to remove a given character from a string 
# a="Adhithi"
# print(a.replace("h",""))#Aditi

# z="F.R.I.E.N.D.S"
# #romove the dot from the above string
# print(z.replace(".",""))

# #WAP to check the number of occurance of a substring in a string
# a="she sells seashells on the sea shore"
# print(a.count("se"))

#take the input from the user and reverse the string
# a=input("enter the string:")
# print(a[::-1])
# #enter the string:Anushka
# # akhsunA

#WAP toc check if a string contains only digits
# a=input("enter the string:")
# if a.isdigit():
#     print("the string contains only digits")
# else:
#     print("the string does not contain only digits")
# enter the string:1234
# the string contains only digits

#WAP to check if a string is palindrome or not
# a=input("enter the string:")
# b=(a[::-1])
# if a==b:
#     print("the string is a palindrome")
# else:
#     print("the string is not a palindrome")
# #enter the string:maam
# the string is a palindrome

#to find number of  vowels in the string
# a=input("enter the string:")
# vowels="aeiouAEIOU"
# count=0
# for char in a:
#     if char in vowels:
#         count+=1
# print("the number of vowels in the string is:", count)

# a=input("enter the string:")
# if (a.istitle()==True):
#     print("the every first character of the string is capital")
# else:
#     print("the every first character of the string is not capital")

# # enter the string:Harry Potter
# # the every first character of the string is capital

#Intoduction to list
#list is a collection which is ordered and changeable. Allows duplicate members,multiple data types can be written in a list
# a=["apple","banana","cherry"]
# # print(a)
# # ['apple', 'banana', 'cherry']
# print(type(a))
# #<class 'list'>
# b=["apple","banana","cherry",12,23.5,True]
# print(b)
# # ['apple', 'banana', 'cherry', 12, 23.5, True]

##Slicing of the lists:
# a=["apple","banana","cherry","orange","kiwi","melon","mango"]
# # print(a[2:5])#['cherry', 'orange', 'kiwi']
# # print(a[:4])#['apple', 'banana', 'cherry', 'orange']
# # print(a[2:])#['cherry', 'orange', 'kiwi', 'melon', 'mango']
# # print(a[:-1])#['apple', 'banana', 'cherry', 'orange', 'kiwi', 'melon']  
# # print(a[-1:-4])
# #[] since the starting index is greater than the ending index
# print(a[-4:-1])#['orange', 'kiwi', 'melon']

# a=["Ironman","Thor","Captain America","Hulk"]
# print(a[-3:-1])
# # ['Thor', 'Captain America']
# print(a[::-1])
# # ['Hulk', 'Captain America', 'Thor', 'Ironman']

#List iteration:
#using for loop
# a=["apple","banana","cherry"]
# for i in a:
#     print(i)
# """
# output:
# apple
# banana
# cherry
# """

#iteration using for loop in range and length function:

# a=["apple","banana","cherry"]
# for i in range(len(a)):
#     print(a[i])
# """
# output:
# apple
# banana
# cherry

# """
# #iteration using while loop
# a=["apple","banana","cherry"]
# i=0
# while i<len(a):
#     print(a[i])
#     i+=1
# """
# output:
# apple
# banana
# cherry

# """

#Using short hand for loop:

# a=["apple","banana","cherry","orange","kiwi","melon","mango","grapes","watermelon","papaya"]
# print([i for i in a if "a" in i])
# ["apple","banana","cherry","orange","kiwi","melon","mango","grapes","watermelon","papaya"]

#list function part1:
a=["Thor","Ironman","Captain America","Hulk"]
# print(a)
# # ['Thor', 'Ironman', 'Captain America', 'Hulk']

# #to find the length of the list
# print(len(a))
# #4

# #to count an occurances of a the particular element in the list
# print(a.count("Thor"))

# #to add to a list
# print(a.append("Spiderman"))
# print(a)
# #['Thor', 'Ironman', 'Captain America', 'Hulk', 'Spiderman']

# #to add many strings to list
# print(a.append(["batsman","superman","tiger"]))
# print(a)#['Thor', 'Ironman', 'Captain America', 'Hulk', ['batsman', 'superman', 'tiger']]

# #to add at the specific location
# print(a.insert(1,"Teacher"))
# print(a)
# #['Thor', 'Teacher', 'Ironman', 'Captain America', 'Hulk']

# #to remove from the list
# a.remove("Hulk")
# print(a)
# #['Thor', 'Ironman', 'Captain America']

# #to remove from the certain location
# a.pop(1)
# print(a)#['Thor', 'Captain America']

#to create a copy of the list
# b=a.copy()
# print(b)
# #['Thor', 'Ironman', 'Captain America', 'Hulk']

# #to access the element
# print(a.index("Ironman"))#1

#to extend the list
# c=['vision','spiderman']
# a.extend(c)
# print(a)#['Thor', 'Ironman', 'Captain America', 'Hulk', 'vision', 'spiderman']


# #to reverse the list
# print(a[::-1])#['Hulk', 'Captain America', 'Ironman', 'Thor']   

#to sort the list
# a.sort()
# print(a)#['Captain America', 'Hulk', 'Ironman', 'Thor']

# #to clear all the data from the list
# a.clear()
# print(a)#[]


#list comprehension
# l1=[30,40,20,60]
# l2=[]
# for i in l1:
#     if(i>45):
#       l2.append((l1))
#       print(l2)#[60]

# l3=[i for i in l1]
# print(l3)
# #[30, 40, 20, 60]

# l3=[i for i in l1 if i>45]
# print(l3)
# #[60]

#PROBLEM SOLVING
# a=["Ross","Rachel","Monica","Joe"]
#swap 1st and 4th element
# a[0],a[3]=a[3],a[0]
# print(a)
#['Joe', 'Rachel', 'Monica', 'Ross']

#add a new value at second position
# a.insert(2,"Anushka")
# print(a)#['Ross', 'Rachel', 'Anushka', 'Monica', 'Joe']

# #WAP to delete the value from the 3rd position
# a.pop(3)
# print(a)#['Ross', 'Rachel', 'Monica']

# b=[13,7,12,10]
# #WAP to multiply all thr numbers in the list
# # mul=1
# # for i in b:
# #     mul*=i
# # print(mul)#10920
    

# #WAP to get the largest number from the list
# #1.arrange the list in asseccending order
# b.sort()
# print(b)
# print("the largest value is",b[-1])

# #WAP to get the smallest number from the list
# b.sort()
# print(b)
# print("the smallest value is",b[0])

#TUPLES():they are unmutable means cannot be changed
# a=('apple','mango','banana')
# print(a)#('apple', 'mango', 'banana')
# print(type(a))#<class 'tuple'>

#slicing and iteration of the TUPLES

# a=('anu','jaya','daya','vaya')
# print(a[1:3])#('jaya', 'daya')
# print(a[::2])#('anu', 'daya')
# print(a[::-1])#('vaya', 'daya', 'jaya', 'anu')
# print(a[0:-1])#('anu', 'jaya', 'daya')

#for loop in tuples
# a=('anu','jaya','daya','vaya')
# # for i in a:
# #     print(i)
# # """
# # anu
# # jaya
# # daya
# # vaya
# # """

# #along with the range and length in for loop

# # for i in range(len(a)):
# #     print(i)
# # """
# # 0
# # 1
# # 2
# # 3
# # """

# #along with while loop

# c=0
# while(c<len(a)):
#     print(a[c])
#     c+=1
# """
# anu
# jaya
# daya
# vaya
# """
#conversions of the tuple and tuple functions

# a=("Oneplus","nokia","redmi")
# print("before conversions:",type(a))
# a=list(a)
# print("after conversions:",type(a))
# # """
# # before conversions: <class 'tuple'>
# # after conversions: <class 'list'>
# # """

# a.append("vivo")
# print(a)
# #['Oneplus', 'nokia', 'redmi', 'vivo']

# a=tuple(a)
# print(a)
# print(type(a))
# """
# ('Oneplus', 'nokia', 'redmi', 'vivo')
# <class 'tuple'>
# """
# print(a.count("nokia"))#1
# print(a.index("nokia"))#1

#DICTIONARY:dictionary allows user to write the data in the form of keys and values
# SCHOOL={
#     "name":"john",
#     "age":14,
#     "gender":"male"
# }
# print(SCHOOL)
# print(type(SCHOOL))
#{'name': 'john', 'age': 14, 'gender': 'male'}
# <class 'dict'>
# print(SCHOOL["age"])#14

#iteration of the dictionaries

#1.printing all the key names one by one
# for i in SCHOOL:
#     print(i)
"""
name
age
gender
"""
# 2.printing all the values names one by one

# for i in SCHOOL:
#     print(SCHOOL[i])

"""
john
14
male
"""
# using value function
# for i in SCHOOL.values():
#     print(i)

"""
john
14
male
"""
# for i in SCHOOL.keys():
#     print(i)

"""
name
age
gender
"""

#return both keys and values which are collectively known as items:
# for x,y in SCHOOL.items():
#     print(x,":",y)
"""
name : john
age : 14
gender : male
"""

#dictionary functions part-1

Student={
    "name":"john",
    "class":"6th",
    "rollno":23
}
#1.get
# x=Student.get("name")
# print(x)
#john

#2.item
# x=Student.items()
# print(x)
#dict_items([('name', 'john'), ('class', '6th'), ('rollno', 23)])

#3.keys
# x=Student.keys()
# print(x)#dict_keys(['name', 'class', 'rollno'])

#4.values
# x=Student.values()
# print(x)
#dict_values(['john', '6th', 23])

#5.copy
# e=Student.copy()
# print(e)
#{'name': 'john', 'class': '6th', 'rollno': 23}

#6.setdefault
# x=Student.setdefault("rollno",24)
# print(x)

#7.pop

#8.update

#9.popitem

#10.clear


#nested dictionaries

# employee={1:{"name":"john","age":24},
#           2:{"name":"avi","age":13},
#           }
# print(employee)
#{1: {'name': 'john', 'age': 24}, 2: {'name': 'avi', 'age': 13}}

# print(employee[2]["age"])#13

#to get the specific major key value**
# print(employee[1])
#{'name': 'john', 'age': 24}

#PROBLEM SOLVING

#1.WAP to sort a dictionary value
# a={"a":12,"b":23,"c":6,"d":91,"e":45}
# a=sorted(a.values())
# print(a)#[6, 12, 23, 45, 91]

#2.WA script Program tp print a dictionary where the keys are numbers between 1 and 15 and the values are squares of keys
# a={}
# for i in range(1,16):
#     a[i]=i*i
# print(a)#{1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81, 10: 100, 11: 121, 12: 144, 13: 169, 14: 196, 15: 225}

# #3.WAP to multiply all the items in a dictionary
# a={"a":1,"b":2,"c":3,"d":4,"e":5}
# product=1
# for i  in a :
#     product*=a[i]
# print(product)
# #120

#4.WAP to sort the dictionary by keys
# a={12:"a",56:"b",23:"c",48:"d",91:"e"}
# a=sorted(a.keys())
# print(a)
#[12, 23, 48, 56, 91]

#intoduction to sets:
#they are unordered ,they are mutable means they can be changed
# a={"ironman","hulk","thor","captain america"}
# print(a)
# print(type(a))
#{'thor', 'hulk', 'ironman', 'captain america'}
# <class 'set'>

#iteration of sets
# for i in a:
#     print(i)
"""
ironman
captain america
thor
hulk

"""
#using while loop
# i=0
# while i<len(a):
#     print(a[i])
#     i+=1

#Sets functions:
#1.add
a={"ironman","hulk","thor","captain america"}
# a.add("Spiderman")
# print(a)
#{'ironman', 'hulk', 'thor', 'captain america', 'Spiderman'}

#2.pop()
# a.pop()
# print(a)#{'thor', 'hulk', 'captain america'}

#3.remove()
# a.remove("thor")
# print(a)
# #{'captain america', 'hulk'}

#4.discard()
# a.discard("hulk")
# print(a)
# #{'ironman', 'thor', 'captain america'}

#copy
# b=a.copy()
# print(b)
#{'captain america', 'hulk', 'ironman', 'thor'}

#6.isdisjoint()
# a={"ironman","hulk","thor","captain america"}
# b={"superman","batman","wonder-women"}
# c={"hulk","thor"}

# print(a.isdisjoint(b))
# #true

# #7.issubset():

# print(a.issubset(c))#False
# print(c.issubset(a))#True

# #8.issuperset()
# print(c.issuperset(a))#False
# print(a.issuperset(c))#True

# #9.update()
# a.update(c)
# print(a)#{'hulk', 'thor', 'ironman', 'captain america'}

# #10.clear()
# a.clear()
# print(a)
# #set()

#11.union()

# print(a.union(b))
#{'superman', 'thor', 'batman', 'hulk', 'ironman', 'wonder-women', 'captain america'}

#12.difference

# print(a.difference(c))
# #{'ironman', 'captain america'}

# #difference update:returns all the changes that have done so far
# a.difference_update(c)
# print(a)
# #{'ironman', 'captain america'}

#14.intersection
# print(a.intersection(c))#{'hulk', 'thor'}

# #15.intersection update:
# print(a.intersection_update(c))
# #{'hulk', 'thor'}

# #16.symmetric difference
# x=a.symmetric_difference(c)
# print(x)

# #17.symmetric_difference_update():
# a.symmetric_difference_update(c)
# print(a)

#problem solving
#wap to find the max and min set
# a={1,2,3,4,5}
# maximum=max(a)
# minimum=min(a)

# print("the maximum is:",maximum)
# print("the minimum is:",minimum)
"""
the maximum is: 5
the minimum is: 1
"""

#wap to find the common elemnets in three lists using sets
# a=[1,5,6,8,2]
# b=[4,5,6,7]
# c=[1,9,6,2,5]
# print(set(a)& set(b)&set(c))
#{5, 6}

#wap to find the difference between 2 sets
# a={1,5,6,8,2}
# b={1,9,6,2,5}
# print(a.difference(b))
#{8}

#wap to remove an item from a set if it is present in the set
# a={1,2,3,4,5}
# a.discard(5)
# print(a)
#{1, 2, 3, 4}


#wap to check if the set is subset of another set .
# a={1,2,3,4,5}
# b={3,4,5}
# print(b.issubset(a))
#True

#INTRODUCTION TO FUNCTIONS

#Functions:they are the set of code ,which once created,they can be used throughout the program
#it helps to break our program into smaller parts and helps it look more organized and manageable.
#they are reusable

#there are 2 parts in functions:
#1.define function
#2.call the function

# def hello():
#     print("hello world")
# hello()
# #hello world

# def var():
#     print("dream")
# var()#dream

#to add 2 number

# def add():
#     x=56
#     y=24
#     z=x+y
#     print(z)
# add()#80

#parameters and arguments

#1.parameters:they are the variables written inside the parenthesis with the name of function

#2.Arguments:They are the values passed to the parameters while calling are function

# def add(x,y):
#     print(x+y)
# add(2,3)#5

#to find the area of the  rectangle
# def rect(length,breadth):
#     Area_of_rect=length*breadth
#     print(Area_of_rect)
# rect(4,5)
#20

#to print the name
# def hello(name):
#     print("hello, my name is: ",name)
# hello("Anu")
# #hello, my name is:  Anu

#to print from the pointer
# def hello(*name):
#     print("hello, my name is: ",name[1])
# hello("Anu","Aradhya","Ananya")
#hello, my name is:  Aradhya

#return statements and recursion in Functions
#return keyword is used to exit a function and return the value of the function

#normal way:
# def hello():
#     print("Hello world")
# hello()

#next level:
# def hello():
#     return("Hello World")
# print(hello())

#Hello world
# Hello World

# def add(a,b):
#     return("a+b is:",a+b)
# print(add(12,13))
#('a+b is:', 25)

#RECURSION:they are commomnly used mathematical and programming concept
#function can call itself,giving us the benifit of looping through data in order to get a result

# def hello():
#     print("hello")
# print(hello())
#hello
# None  

#1.factorial
# def fact(n):
#     if n==1:
#         return(1)
#     else:
#         return (n)*fact(n-1)
# print(fact(5))
#120

#lambda function:when the anonymous function is required for a short period of time
#it takes numerous arguments
#it can only have one expression

# a=lambda b:b*5
# print(a(4))
#20

# x=lambda a,b,c:(a+b)*c
# print(x(3,7,2))
#20

#local and global variables
#local variables:they are the restricted to only one block of the code and cannot be changed throughput the program

#global variables:they are  not restricted to one block of the code  and can be changed throughout the the program

# x=24
# def hello():
#     x=25
#     return(x)
# print(hello())#25

# print(x)#24


# x=24
# def hello():
#     global x
#     x=25
#     return(x)
# print(hello())#25

# print(x)#25

#PROBLEM SOLVING
#WAP USING FUNCTION TO FIND THE MAXIMUM OF 3 NUMBERS IN PYTHON

# def max_val(a,b,c):
#     if a>b and a>c:
#         print("A is greater")
#     elif b>a and b>c:
#         print("B is greater")
#     else:
#         print("C is greater")
# max_val(15,24,29)
# #C is greater

# def create_list():
#     l=[]
#     for i in range(1,31):
#         l.append(i**2)
#     print(l)
# create_list()

#[1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289, 324, 361, 400, 441, 484, 529, 576, 625, 676, 729, 784, 841, 900]

#WA Python function that takes a number as a parameter and check if the number is prime or not

# def prime(num):
#      for i in range(2,num):
#          if num%i!=0:
#              print(num,"It is a Prime number")
#              break
#          else:
#             print(num,"Not a prime number")
# prime(14)
#14 Not a prime number


#wap function to sum all the numbers in the list

# def sum(num):
#     sum=0
#     for i in num:
#        sum+=i
#     return(sum)
# print(sum([1,2,3,4,5,6])) #21

#wap to solve FIBONACCI SEQUENCE using RECURSION
#0 1 1 2 3 5 8 13 21

# def fs(num):
#     if num ==1:
#         return(0)
#     elif num == 2:
#         return (1)
#     else:
#         return(fs(num-1)+fs(num-2))

# print(fs(7))
#8


#MODULES

#they are the (.py) files that contains set of the functions you want to include in your program

# import datetime
# # x=datetime.datetime.now()
# # print(x)

# #2026-06-16 16:09:17.526827

# y=datetime.datetime(1997,10,14)
# print(y.strftime("%A"))#Tuesday
# print(y.strftime("%a"))#Tue
# print(y.strftime("%B"))#October
# print(y.strftime("%m"))#10
# print(y.strftime("%Y"))#1997
# print(y.strftime("%y"))#97
# print(y.strftime("%A"))
# print(y.strftime("%M"))
# print(y.strftime("%S"))
# print(y.strftime("%f"))

# import random
# x=random.randint(1,10)
# print(x)
#10
#2
#it gives the random number after each run

# import random
# l=["Heads","Tails"]
# x=random.choice(l)
# print(x)
#Heads or tails each time it varies

# import math
# x=max(13,24,67)
# print(x)#67
# y=min(12,34,6)
# print(y)#6

# a=pow(2,4)#2*2*2*2
# print(a)#16

# b=math.sqrt(49)
# print(b)#7.0

# #abs:converts any negative numbers to positive numbers
# c=abs(-12)
# print(c)#12

# d=math.ceil(2.4)
# print(d)#3

# m=math.floor(2.4)
# print(m)#2


#CREATION MODULES
#To create a module,all you need to do is create(.py) file in a similar path to your python file.
#inside tht file,you can add required functions you need your program to perform.
#to call the module inside your program,all you need to do is use import keyword followed by your name of your .py file
#written code in the demo.py

# import demo
# # a=demo.add(2,3)
# # print(a)
# #the sum of the number is: 5

# b=demo.employee["name"]
# print(b)#john

