password=(input("Enter password:"))
if len(password)<6:
    len(password)
    print("Weak password")
elif len(password)<=9:
    print("medium password")
else:
    print("strong password")

number=(int(input("Enter number:")))
if number%3==0 and number%5==0:
    print("Special number")
elif number%3==0:
    print("Multiple of 3")
elif number%5==0:
    print("Multiple of 5")
else:
    print("Normal number")


character = input("Enter character:")
if character in "aeiouAEIOU":
    print("Vowel")
elif character.isalpha():
    print("Consonant")
elif character.isdigit():
    print("Digit")
else:
    print("Special Character")

recharge=(int(input("Enter recharge amount:")))
if recharge<0:
    print("Invlid recharge")
elif recharge<=99:
    print("Basic plan")
elif recharge<=199:
    print("Silver plan")
elif recharge<=499:
    print("Gold plan")
else:
    print("Premium plan")

amount=(int(input("Enter purchase amount:")))
coupon=(input("Enter coupon code:"))
if coupon=="No":
    print("No discount")
elif coupon=="save10":
    discount=amount*10/100
    print("Discount:",discount)
    print("Final amount:",amount-discount)
elif coupon=="save20":
    discount=amount*20/100
    print("Discount:",discount)
    print("Final amount:",amount-discount)
else:
    print("invalid coupon")

Year = int(input("Enter Year:"))
if Year % 400 == 0:
    print("Leap Year")
elif Year % 100 == 0:
    print("Not Leap Year")
elif Year % 4 == 0:
    print("Leap Year")
else:
    print("Not Leap Year")


