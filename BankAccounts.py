# -*- coding: utf-8 -*-
"""
Created on Wed Aug 27 2025

@author: Soniwath Mi
Practice C7P4: 
    Create 3 classes, namely, BankAccount, SilverAccount and GoldAccount,
where SilverAccount is a child class of BankAccount, GoldAccount is a child class
of SilverAccount.

"""

class BankAccount:
    """
    
    Create a normal bank account
    
    Attributes
    ----------
    acc_holder : str
        Name of the account owner.
    balance : int/float
        Amount of money the acc_holder has
    
    Methods
    -------
    checkBalance() :
        Check remaining money in the acc
    deposit() :
        Add money to the acc
    withdraw() :
        Withdraw money from the acc
    """
    # Default values to be positive only
    deposit_limit = float("inf")
    withdraw_limit = float("inf")
    
    def __init__(self, holder, currency = "$", acc_type = "Normal", balance = 0.0):
        """
        Initialize a new bank account instance.

        Parameters
        ----------
        holder : str
            Name of the account owner.
        currency : str
            Type of currency. The default is "$".
        acc_type : str
            Type of the account. The default is "Normal".
        balance : float/int
            Account balance. The default is 0.0.

        Returns
        -------
        None.

        """
        self.holder = holder
        self.currency = currency
        self.acc_type = acc_type
        self._balance = balance # protected value 
        
    @property
    def balance(self):
        """
        Get the value of the current balance.

        Returns
        -------
        float/int
            The current balance amount in the account.

        """
        return self._balance
    
    def checkBalance(self):
        """
        Print out all the informations regarding the account.

        """
        print("-" * 10 + "Account Information" + "-" * 10)
        print(f"| Account Holder: {self.holder}       |")
        print(f"| Account Type: {self.acc_type}                |")
        print(f"| Remaining Balance: {self._balance}{self.currency}             |")
        print("-" * 39)
        
    def deposit(self, amount):
        """
        Deposit a specific amount of money into account.

        Parameters
        ----------
        amount : float/int
            The amount of money to deposit into account.

        Notes
        -------
        - If `amount` is less than or equal to 0, Invalid amount!
        -If `amount` if greater than default deposit amount, Deny deposition.
        -If `amount` is valid, update the current balance and print out.

        """
        
        if (amount <= 0 ):
            print("| Invalid deposit amount!             |")
            
        elif ( amount > self.deposit_limit ):
            print(f"| Cannot deposit more than {self.deposit_limit}{self.currency}     |")
        
        else:
            self._balance += amount
            print("=" * 9 + " Deposit Successfully " + "=" * 8)
            print(f"| Current Balance : {self.balance}{self.currency}           |")
            print("=" * 39)
        
    def withdraw(self, amount):
        """
        Withdraw a specific amount of money from account.

        Parameters
        ----------
        amount : float/int
            The amount of money to withdraw from account.

        Notes
        -------
        - If `amount` is less than or equal to 0, Invalid amount!
        -If `amount` if greater than default deposit amount, Denied deposition.
        -If `amount` is valid, update the current balance and print out.

        """
        if (amount <= 0):
            print("| Invalid withdraw amount!            |")
        
        elif ( amount > self.withdraw_limit ):
            print(f"| Cannot withdraw more than {self.withdraw_limit}{self.currency}    |")
            
        elif ( amount > self.balance ):
            print("| Insufficient balance!               |")
            print(f"| You only have {self.balance}{self.currency}               |")
            
        else: 
            self._balance -= amount
            print("=" * 9 + " Withdraw Successfully " + "=" * 7)
            print(f"| Current Balance : {self.balance}{self.currency}            |")
            print("=" * 39)
    
    
    
class SilverAccount(BankAccount): 
    """
    Create a silver bank account that has default deposit and withraw limits.
    
    Attributes
    ----------
    holder : str
        Name of the account holder.
    currency : str
        Default currency of the balance .
    acc_type : str
        Type of the bank account (e.g. normal, silver, gold)
    balance : int/float
        Amount of money the account holder has. (Default = 0)
    deposit_limit: int/float
        Upper limit amount of deposit. (Default = 10000)
    withdraw_limit: int/float
        Upper limit amount of withdraw. (Defualt = 5000)
       
    Methods
    -------
    checkBalance() :
        Check remaining money in the account.
    deposit(amount) :
        Add money to the account.
    withdraw(amount) :
        Withdraw money from the account.
    """
    
    deposit_limit = 10000
    withdraw_limit = 5000
    
    def __init__(self, holder, currency, acc_type, balance = 0.0):
        super().__init__(holder, currency, acc_type = "Silver", balance = balance)

    
class GoldenAccount(SilverAccount): 
    """
    Create a gold bank account that has default deposit and withraw limits.
    
    Attributes
    ----------
    holder : str
        Name of the account holder.
    currency : str
        Default currency of the balance .
    acc_type : str
        Type of the bank account (e.g. normal, silver, gold)
    balance : int/float
        Amount of money the account holder has. (Default = 0)
    deposit_limit: int/float
        Upper limit amount of deposit. (Default = 100000)
    withdraw_limit: int/float
        Upper limit amount of withdraw. (Defualt = 50000)
       
    Methods
    -------
    checkBalance() :
        Check remaining money in the account.
    deposit(amount) :
        Add money to the account.
    withdraw(amount) :
        Withdraw money from the account.
    """
    
    deposit_limit = 100000
    withdraw_limit = 50000
    
    def __init__(self, holder, currency, acc_type, balance = 0.0):
        super().__init__(holder, currency, acc_type = "Gold", balance = balance)

    
    