# print("Anusree")
#print(10)
#this is a comment
'''svgfehr
rgdhd
gffh
drtyt
ygyhy'''

# x=10
# print(x)
# print(type(x))
# y="Anaswara"
# print(type(y))

#DATA TYPES
#NUMERIC-int,float,complex
# x=10
# y=2.5
# z=3+6j
# print(x,y,z)
# print(type(x))
# print(type(y))
# print(type(z))
# a=float(x)
# print(a)
# print(type(a))
# b=int(y)
# print(b)
# print(type(b))
# c=complex(x)
# print(c)
# print(type(c))

#TEXT TYPE-string
# x="Python is a programming language"
# print(x)
# print(type(x))
# print(len(x))
# print(x[10])
# print(x[10:15])
# print(x[10:])
# print(x[:10])
# print(x[-1])
# print(x[-10:-5])
# print(x[-10:])
# print(x[:-10])
# print("is" in x)
# print("w" in x)
# print("is" not in x)
# print("w" not in x)

# print(x.upper())
# print(x.lower())
# y="      helloo"
# print(y)
# print(y.strip())
# print(x.replace("Python","Java"))
# print(x.split(" "))
# print(x.count("a"))

#operator
#1.Arithmetic :+,-,/,*,**,%,//
#2.Assignment :=,+=,-=,/=,*=...
#3.Comparison :==,!=,<,>,<=,>=
#4.Logical    :and,or,not
#5.Membership :in,not in
#6.Identity   :is,is not
#7.Bitwise    :&&,||,^,~..
# x=10
# print(x+5)
# x+=5  #x=x+5
# print(x)

#SEQUANCE-LIST,TUPLE
# x=["apple","banana","orange","mango","apple"]
# print(x)
# print(x.count("apple"))
# print(type(x))
# print(len(x))

# print(x[1])
# print(x[1:3])
# print(x[1:])
# print(x[:3])
# print(x[-1])
# print(x[-3:-1])
# print(x[-3:])
# print(x[:-2])
# print("apple" in x)
# print("grapes" not in x)
# for i in x:
#     print(i)

# x[1]="grapes"
# print(x)
# x.append("kiwi")
# print(x)
# x.insert(2,"lemon")
# print(x)
# y=[1,2,3,4]
# y.extend(x)
# print(y)

# print(x)
# x.sort()
# print(x)
# x.sort(reverse=True)
# print(x)

# a=x.copy()
# print(a)

# x.remove("lemon")
# print(x)
# x.pop(1)
# print(x)
# x.pop()
# print(x)
# del x[1]
# print(x)
# x.clear()
# print(x)
# del x
# print(x)

#TUPLE
# x=(1,2,3,4,5,2,3)
# print(x)
# print(type(x))
# print(len(x))

# print(x[1])
# print(x[1:3])
# print(x[1:])
# print(x[:3])
# print(x[-1])
# print(x[-3:-1])
# print(x[-3:])
# print(x[:-2])
# print("apple" in x)
# print("grapes" not in x)
# for i in x:
#     print(i)
# y=list(x)
# print(y)
# y[0]=10
# print(y)
# x=tuple(y)
# print(x)
# y=("apple","orange")
# print(x+y)

#SET
# x={1,2,3,4,5,2,4,6}
# print(x)
# print(type(x))
# print(len(x))

# print(2 in x)
# print(10 not in x)
# for i in x:
#     print(i)

# x.add(10)
# print(x)
# y={1,5,9,7,8}
# x.update(y)
# print(x)

# a={1,2,3,4,5}
# b={2,3,6,7,8}
# c=a.union(b)
# print(c)
# d=a.intersection(b)
# print(d)
# e=a.difference(b)
# print(e)
# f=a.symmetric_difference(b)
# print(f)

# print(x)
# x.remove(6)
# print(x)
# x.pop()
# print(x)
# x.clear()
# print(x)
# del x

#MAPPING -DICTIONARY
# x={"name":"anusree","age":20,"course":"python"}
# print(x)
# print(type(x))
# print(len(x))
# print(x["course"])
# print(x.get("name"))
# print(x.keys())
# print(x.values())
# print(x.items())
# print("name" in x)
# print("course" not in x)
# for i in x:
#     print(i)
# for i in x:
#     print(x[i])

# x["name"]="mirsha"
# print(x)
# x.update({"name":"swiba"})
# print(x)

# x["place"]="kochi"
# print(x)
# x.update({"phno":9874})
# print(x)

# a=x.copy()
# print(a)

# x.pop("place")
# print(x)
# x.popitem()
# print(x)
# del x["course"]
# print(x)
# x.clear()
# print(x)
# del x

#CONDITION STATEMENT
# x=50
# y=50
# if x>y:
#     print(x," is greater")
# elif x==y:
#     print("equal")
# else:
#     print(y," is greater")

# x=int(input("enter first number"))
# y=int(input("enter second number"))
# if x>y:
#     print("the largest number is",x)
# elif x==y:
#     print("equal")
# else:
#     print(y," is greater")

# x=int(input("enther first number")) #20
# y=int(input("enther second number")) #40
# z=int(input("enther third number")) #30
# if x>y and x>z:
#     print("x is largest")
# elif y>x and y>z:
#     print("y largest")
# else:
#     print("z is largest")

#loop -while

# i=1
# while i<=10:
#     print(i)
#     i+=1

# i=1
# while i<=10:
#     if i%2!=0:
#         print(i)
#     i+=1

#for
# for i in range(1,11,2):
#     print(i)

# for i in range(1,6):
#     print("*"*i)
# x=int(input("enter the starting "))
# y=int(input("enter the limit"))
# for i in range(x,y+1):
#     print(i)

# def display():
#     print("My name is Anusree")

# display()
# display()

# def add(x,y):
#     print(x+y)
# a=int(input("enter number"))
# b=int(input("enter number"))
# add(10,20)
# add(30,40)
# add(a,b)

# def even(limit):
#     for i in range(1,limit+1):
#         if i%2==0:
#             print(i)
# a=int(input("enter limit"))
# even(a)
# def sum(x):
#     return x+10
# print(sum(20))

# y=sum(50)
# print(y)

#EXCEPTION HANDLING
# try:
#     print(x)
# except:
#     print("There is an error")

# try:
#     x=10
#     print(x+"hi")
# except NameError:
#     print("error occured:check the variable")
# except TypeError:
#     print("check the type")
# except:
#     print("error")

# x=int(input("enter other than value 5:"))
# if x==5:
#     raise Exception("value 5 is not allowed")
# else:
#     print("you entered the right value",x)

#FILE HANDLING
# f=open("sampleeeee.txt","x")
# f=open("sample.txt","w")
# f.write("Python is a programming language\n")
# f.write("easy to learn\n")
# f.close()
# f=open("sample.txt","a")
# f.write("interpreted language")
# f.close()
# f=open("sample.txt","r")
# # x=f.read()
# # x=f.read(10)
# x=f.readline()
# y=f.readline()
# print(x)
# print(y)
# f.close()
# import os
# os.remove("sampleeeee.txt")

class fruits:
    x="sweet"
    y="tasty"
orange=fruits()
print(orange.y)

print("changed")