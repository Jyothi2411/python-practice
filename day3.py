username=(input("Enter your insta username:"))
password=(int(input("Enter your insta password:")))
if username=="ami_io":
         if password==134:
            print("You are login")
         else:
            print("Wrong password")
else:
   print("wrong username")

maths = int(input("Enter maths marks:"))
english = int(input("Enter english marks:"))
science = int(input("Enter science marks:"))

if maths < 35 or english < 35 or science < 35:
    print("Fail")
else:
    average = (maths + english + science) / 3

    if average >= 90:
        print("A Grade")
    elif average >= 75:
        print("B Grade")
    else:
        print("C Grade")

shopping=(int(input("Enter Purchase Amount:")))
if shopping <1000:
  print("No Discount")
elif shopping>=1000 and shopping<=5000:
  discount=shopping*10/100
  print("discount:",discount)
  print("Final amount:",shopping-discount)
elif shopping >5000:
  discount=shopping*20/100
  print("discount:",discount)
  print("Final amount:",shopping-discount)
else:
  print("Invalid")        

balance = int(input("Enter balance:"))
withdrawal = int(input("Enter withdrawal Amount:"))

if withdrawal <= 0:
    print("Invalid Amount")

elif withdrawal > balance:
    print("Insufficient Balance")

else:
    remaining = balance - withdrawal
    print("Withdrawal Successfully")
    print("Remaining Balance:", remaining)  


age = int(input("Enter Your age:"))
if age < 0:
    print("Invalid")
elif age < 5:
    print("Free Ticket")
elif age <= 17:
    print("Ticket cost: 100")
elif age <= 59:
    print("Ticket cost: 200")
else:
    print("Ticket cost: 150")

amount=(int(input("Enter Order amount:"))) 
if amount<0:
   print("Invalid amount") 
elif amount<=499:
   Charges=50
   print("Delivery Charges:",Charges)
   print("Total=",amount+Charges)
elif amount<=999:
   Charges=25
   print("Delivery Charges:",Charges)
   print("Total=",amount+Charges)
else:
   print("Free Delivery:")
   print("Total=",amount)



