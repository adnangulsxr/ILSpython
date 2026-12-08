#ENCAPSULATION
# class Bank:
#     def __init__(self,balance):
#         self.__balance=balance

#     def display_balance(self):
#         print('the balance is :',self.__balance)
# obj1=Bank(5000000)

# obj1.display_balance()

class Bank:
    def __init__(self,name,account,contact,address,accesskey,balance):
        self.name=name
        self._account=account
        self.__contact=contact
        self.__address=address
        self.__accesskey=accesskey
        self.__balance=balance
    def display(Self):
        print('The name of the user is :', Self.name)
        print('The account number is :', Self._account)
        print('The contact number is :', Self.__contact)
        print('The address of the user is :', Self.__address)
        print('The accesskey is :', Self.__accesskey)
        print('The balance of the account is :', Self.__balance)
        