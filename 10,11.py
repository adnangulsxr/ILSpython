# product=input("Enter the product name:")
# if product=="belt":
#     print("The cost is $250")
# elif product=="sweater" or product=="sweatshirt":
#     print("The cost is $700")
# elif product=="jeans" or product=="pants":
#     print("The cost is $890")
# else:
#     print("wrong product entered")
# triple_number=int(input("enter your number  "))
# if triple_number==10:
#     print("The triple of the number is:", triple_number*3)
# elif triple_number==20:
#     print("The triple of the number is:", triple_number*3)
# elif triple_number==30:
#     print("The triple of the number is:", triple_number*3)
# elif triple_number==40:
#     print("The triple of the number is:", triple_number*3)
# elif triple_number==50:
#     print("The triple of the number is:", triple_number*3)
# else:
#     print("the number is wrong")
#TASK
#Calculation system
print("Calculation System")
num1=int(input('Enter first number:'))
num2=int(input('Enter second number:'))
opr=input("Choose oprator:+,-,*,/,%,//:")
if opr=='+':
    print("add:",num1+num2)
elif opr=="-":
    print('Sub:',num1-num2)
elif opr=='*':
    print("Mul:",num1*num2)
elif opr=='/':
    print('Div:',num1/num2)
elif opr=='%':
    print("Remainder:")
elif opr=='//':
    print("Float:",num1//num2)
else:
    print("ILLEGAL")




