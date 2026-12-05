age=18
age=(float(age))
print(age)
print(type(age))

name=18.3
name=(int(name))
print(name)
print(type(name))

num1=(int(input("Enter num1 value:")))
num2=(int(input("Enter num2 value:")))
print("Addition:",num1+num2)
print("Subtraction:",num1-num2)
print("Multiplication:",num1*num2)
print("Division:",num1/num2)
print("Floor Division:",num1//num2)
print("Modulus:",num1%num2)
print("Exponent:",num1**num2)

num1=(int(input("Enter num1 value:")))
num2=(int(input("Enter num2 value:")))
print("Equal:",num1==num2)
print("NotEqual:",num1!=num2)
print("Greater Than:",num1>num2)
print("Less Than:",num1<num2)
print("Greater Than or Equal:",num1>=num2)
print("Less Than or Equal:",num1<=num2)

num1=(int(input("Enter num1 value:")))
num2=(int(input("Enter num2 value:")))
print("AND:",num1>12 and num2>4)
print("OR:",num1>12 or num2>4)
print("NOT:", not num2>4)
num=(int(input("Enter a number:")))
if num >0:
    print("Positive")
elif num <0:
    print("Negative")
else:
    print("zero")

num=(int(input("Enter a num:")))
if num %2 ==0:
        print("Even")
else:
        print("odd")

num1=(int(input("Enter num1 value:")))
num2=(int(input("Enter num2 value:")))
if num1>num2:
      print("num1 is big")
elif num1<num2:
      print("num2 is big")
else:
      print("Both are equal")
