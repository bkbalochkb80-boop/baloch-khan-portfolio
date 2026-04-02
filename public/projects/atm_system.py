print("Welcome to UBL sir!")
print("Kindly Enter your pin to continue~~")
pin=int(input("Enter your pin : "))
BankBal=10000

if pin==6767 :
    print("Sir would you like to withdraw or Deposit Cash")
    descision=input("What you want to do sir!  :  ")

    
    if descision=='withdraw' :
        print("Enter an amount to withdraw``")
        amount=int(input("Enter an amount : "))
        
        if amount<=10000 :
            BankBal=10000
            print(" Sir you want to withdraw ",amount)
            print("You got ",amount,"in cash!")
            remain=BankBal-amount
            print("Now remaining ",remain)
            print("Thank you for using the ATM~~~ ")
            
            
        else :
            BankBal=10000
            print("Sir you entered ",amount)
            print("Insufficient Balance!")
            print("Your ",BankBal,"is less than the amount you want")
            print("Balance is ",BankBal)
    
    elif descision=='deposit' :
        print("Sir how much money you wnat to deposit !")
        deposit=int(input("Enter amount to deposit : "))
        print("You want to deposit ",deposit)
        Final=BankBal+deposit
        print("Now your Bankbalance is ",Final)
        
    else :
        print("Sir kindly select between withdraw and deposit !!!")
        
    
else :
    print("Your pin is incorrect !")