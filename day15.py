'''
Practice Question — Banking System (Multilevel Inheritance)

Difficulty Level: 2 — Python

Design a simple Banking System using multilevel inheritance and constructor data passing.

Requirements
1. Create a base class BankAccount
    Data Members
    account_holder
    account_number
    balance
Tasks
    Initialize all values using a constructor.
Create methods:
    deposit(amount)
    withdraw(amount)
    display_account()
2. Create a derived class SavingsAccount inheriting from BankAccount
Additional Data Members
    interest_rate
    minimum_balance
    Tasks
Use super() to pass required data to the parent constructor.
Add a method:
        calculate_interest()
        Prevent withdrawal if balance goes below minimum balance.
3. Create another derived class PremiumSavingsAccount inheriting from SavingsAccount
Additional Data Members
    reward_points
    loan_eligibility

Tasks
    Pass constructor data properly through all inheritance levels.
Add methods:
    add_reward_points(points)
    check_loan_eligibility()
    Create a method display_full_details() that shows:
Account Holder
Account Number
Balance
Interest Rate
Minimum Balance
Reward Points
Loan Eligibility
Main Program Requirements
Create at least 2 PremiumSavingsAccount objects
Pass all required values through constructors
Perform:
Deposit
Withdrawal
Interest calculation
Reward point update
Display final account details

'''


class BankAccount():
    def __init__(self, acc_holder,acc_num, balance =0):
        self.account_holder = acc_holder
        self.account_number = acc_num
        self.balance = balance


    def depoit(self, amount):
        self.balance = self.balance + amount
        return self.balance

    def withdraw(self,amount):
        if amount>self.balance:
            return "Insufficient Balance"
        elif(amount<=0):
            return "Number should in greater than zero"
        else:
            self.balance = self.balance- amount
            return self.balance

    def display_info(self):
        return {
            "acc_holder":self.account_holder
        }


class SavingsAccount(BankAccount):
    def __init__(self,interest_rate, mini_balance, acc_holder, acc_num, balance=0):
        self.interest_rate = interest_rate,
        self.mini_balance = mini_balance
        super().__init__(acc_holder, acc_num, balance)

    def calculate_interest(self):
        amount = self.balance * (self.interest_rate/100)
        total_amount = self.depoit(amount)
        return total_amount