#importing the wanted module
import random
from abc import ABC ,abstractmethod
#creating the class 
class bank_account(ABC):
    @abstractmethod
    def transaction(self):                #initializing the transaction method
        pass
#creating the another class 
class Account():
    print("-----------------------------------------")            #heading of bank
    print("**** WELCOME TO HDFC BAKNING SYSTEM ****")
    print("-----------------------------------------")
    def __init__ (self):                                      #initailizing the wanted details
        self.Acc_name=" "
        self.age=int(0)
        self._Acc_number=int(0)
        self.__Acc_balance=int(0)
    def acc_set_details(self):                                  #printing the wanted details
        while True:
         print("\n")
         self.Acc_name=input("Enter account holder name:")
         self.age=int(input("Enter the age:"))
         if self.age<18 or self.age>100:                                      #if the age is below 18 ,it does not executed
            print("sorry..! you dont have the valid age to create the bank account..!")
            print("Try again...!")                               #it returns the try again until age is above 18.
            print("------------------------------------")
         else:
            self._Acc_number=random.randint(10000000,100000000)               #it return the random account number
            print("Accont Number:",self._Acc_number)
            print("\n")
            print("BANK ACCOUNT CREATED SUCESSFULLY...!")                             #it tells about after the account number created sucessfully
            print("------------------------------------")
            break
         #creating account pin number 
    def acc_pin_no(self):
        correct_pin=int(input("enter the correct pin no:"))                #enter the correct pin no
        print("Don't tell the pin number to anyone.......")
        print("---------------------------------------------------")
        attempt=0
        max_attempt=3                                                   #only enter the pin three times
        while attempt<max_attempt:                                          #check while condition
            enter_pin_no=int(input("enter the pin no:"))                      #enter the pin number to allow for the bank account
            if enter_pin_no!=correct_pin:
                attempt+=1
                print("wrong pin number...... enter the valid pin number....")       #it print when the enterd pin no is wrong
                print("---------------------------------------------------")
                
                if attempt==max_attempt:
                    
                    print("sorry , too many attempt are not allowed ...we are blocking the account....!")           #it prints if the attempts over
                    print ("please go to bank... and check your pin number....")
                    
            else:
                print("Correct pin number")                      #it prinnts when the pin is correct
                break
       
    def get_balance(self):
         # it return the current balance 
        return self.__Acc_balance
    def set_balance(self,amount):                  #it store the current balance
        self.__Acc_balance = amount
   
    def Acc_details(self):                          #IT PRINTS THE ACCOUNT HOLDER THE DATAILS WHEN WE WANT TO SEE
        print("------------------------------------")
        print("Acount holder name:",self.Acc_name.upper())
        print("Holder age:",self.age)
        print("Account Number:",self._Acc_number)

    #creating the child class of the account, bank account
class atm(Account,bank_account):
    def transaction(self):
        print("\n")

    def check_balance(self):                #ITS CHECK THE BALANCED
       
        print("------------------------------------")
        print("ATM TRANSACTION IS STARTED......")
        print("\n")
        print("Current balance: ₹",self.get_balance())                 #IT PRINTS THE CURRENT BALANCE initially 0
        

    def deposit(self):                                                 #declaring method for deposit the money
         cb=self.get_balance()                                      
         print("------------------------------------")
         amount=int(input("Enter deposit the amount: ₹"))               #enter the money that user want to deposit
         if amount>0:                                                   #the deposit money must be greater than 0 because we can noy deposit 0 value
            nb=cb+amount
            self.set_balance(int(nb))
            print("UPDATED....After the deposit money: ₹",nb)            #after deposit the money is updated
            print("\n")
         else:
            print("Enter the valid deposit amount:")                    #if we enter the 0 value it ask the valid value
            amount=int(input("Enter deposit the amount: ₹"))
            nb=cb+amount
            self.set_balance(int(nb))
            print("UPDATED....After the deposit money: ₹",nb)               #after deposit the money is updated
            print("\n")

    def withdraw(self):                                              #declaration of withdraw method
        cb=self.get_balance()
        print("------------------------------------")
        amount=int(input("Enter withdraw amount: ₹"))                       #enter the amount you want for wthdraw
        if amount<=0 or amount>cb:                                           #if account balance is 0
            print("No funds are available......!")                            #it returns the nofunds in the account
        else:
            nb=cb-amount
            self.set_balance(int(nb))
            print("UPDATED...After the withdraw amount: ₹",nb)                #if the account have amount , it will update the amount value
   
a = atm()
a.acc_set_details()                                 #creating the objecct of the class & call the methods
a.transaction()
a.acc_pin_no()


#creating the do while for executing the code as much as we want 
while True:
    print("----------------------------------")
    print("ATM MENU")                                     #choose the option for performing the wanted transaction
    print("1.Check balance")
    print("2.Deposit money")
    print("3.Withdraw money")
    print("4.Account details")
    print("5.Exit")
    print("\n")
    choice=int(input("Enter the choice 1 to 5:"))
    if choice==1:                                  #if the choice is one , it check the balance of account
        a.check_balance()
        print("\n")                                 #if the choice is two , it will deposit the amount from the amount
    elif choice==2:
        a.deposit()                          
        print("\n")
    elif choice==3:                             #if the choice is 3 , it will withdraw the amount from the account
        a.withdraw()
        print("\n")
    elif choice==4:                                  #if the choice is 4, it will return the account details like name, age and account number
        a.Acc_details()
        print("\n")
    elif choice==5:                                #if the choice is 5,it will exit from the transaction
        print("------------------------------------")
        print("Visit again...")
        print("Thanking you exiting...!")
        print("------------------------------------")
        break
    else:
        print("Enter the valid choice...")            #it will execute,if the choice out of the values
        print("\n")
    
    
    