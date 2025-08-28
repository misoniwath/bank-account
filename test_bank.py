# -*- coding: utf-8 -*-
"""
Created on Wed Aug 27 02:04:22 2025

@author: Soniwath Mi

Program: Test Bank account program with different type of accounts
"""

from BankAccounts import *

myacc1 = BankAccount("CHENDA MANITH", '$', "Normal")
myacc2 = SilverAccount("CHENDA MANITH", '$', "Silver")
myacc3 = GoldenAccount("CHENDA MANITH", '$', "Gold")

#%% Test set 1
myacc1.checkBalance()
myacc1.deposit(0)
myacc1.deposit(-10)
myacc1.deposit(1000)
myacc1.withdraw(250.50)
myacc1.checkBalance()
myacc1.withdraw(1000)


#%% Test set 2
myacc2.checkBalance()
myacc2.deposit(-100)
myacc2.deposit(15000)
myacc2.deposit(9000)
myacc2.withdraw(0)
myacc2.withdraw(8500)
myacc2.withdraw(5000)   
myacc2.checkBalance()
myacc2.withdraw(5000)

#%% Test set 3
myacc3.checkBalance()
myacc3.deposit(-100)
myacc3.deposit(1000000)
myacc3.deposit(99000)
myacc3.withdraw(55000)
myacc3.withdraw(45000)
myacc3.checkBalance()