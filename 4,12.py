# class BankAccount:

#     def __init__(self, name, balance):
#         self.name = name
#         self.__balance = balance

#     def deposit(self, amount):

#         if amount > 0:
#             self.__balance += amount
#             print("Amount deposited successfully!")

#         else:
#             print("Invalid deposit amount!")

#     def withdraw(self, amount):

#         if amount > 0 and amount <= self.__balance:
#             self.__balance -= amount
#             print("Withdrawal successful!")

#         else:
#             print("Insufficient balance or invalid amount!")

#     def check_balance(self):
#         print("Current Balance:", self.__balance)


# account1 = BankAccount("Ayaan", 50000)

# account1.check_balance()

# account1.deposit(10000)

# account1.withdraw(15000)

# account1.check_balance()





