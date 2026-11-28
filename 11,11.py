#passsword checking
# email=input("enter your email:")
# if email=="adnangul@gmail.com":
#     password=input("enter your password:")
#     if password=="6969":
#         otp=input('enter 2fa code : ')
#         if otp=="54923":
#             print("authentiocatoon successful")
#         else:
#             print('invalid 2fa....')
#     else:
#         print('incorrect password...')
# else:
#     print('invalid email ....')
#DRIVING LICENSE
# LL=input("Is your learners license valid:")
# if LL=="Yes":
#     print("Congratulations you are eligible for DL Test")
#     AGE=input("Enter your age:")
#     if AGE>="18":
#         print("Congratulations you are eligible for DL Test")
#     else:
#         print("You are not eligible because you are young")
# else:
#     print("You do not have a valid LL")
#TASK
numa = int(input("Enter the first number:"))
numb = int(input("Enter the second number:"))
numc = int(input("Enter the third number:"))

if numa > numb:
    if numa > numc:
        print(numa, "is the largest number")
    else:
        print(numc, "is the largest number")
else:
    if numb > numc:
        print(numb, "is the largest number")
    else:
        print(numc, "is the largest number")
    
