
# # here we begin the project 
from plyer import notification
from datetime import datetime
import time
import csv
import os
import matplotlib.pyplot as plt
from playsound import playsound
print("----------welcome TO Your Expense Tracker - By Himanshu--------------")
budget = int(input("Enter Your Today's Budget:\n"))
total_expense = 0
expenses = []
current_date = datetime.now().strftime("%d-%M-%Y")
while True:
    print("\n1. Add Expense")      
    print("2. View All Expenses")
    print("3. Search Expense")
    print("4. Update Income")
    print("5. Delete Expense")
    print("6. Monthly Expense")
    print("7. Category Report")
    print("8. budget alert !!")
    print("9. export your expense to csv")
    print("10. Expense Visualization")
    print("11. Exit")
    choice = int(input("enter your choice"))        
    match choice:
             case 1:
                 #here you add your expense
                 name = input("enter your name:\n")
                 amount = float(input("enter your amount:\n"))
                 category = input("enter your category:\n")
                 current_date = datetime.now().strftime("%d-%m-%Y")
                 expense = {
                     "name" : name,
                     "amount" : amount,
                     "category" : category ,
                      "date"    : current_date
                 }
                 expenses.append(expense)
                 total_expense += amount

                 #print(expense)

                 print("expenses added successfully")
                 #break;

             case 2:
                 #here you show your all expense
                 #print(expenses)
                 if len(expenses) == 0:
                     print("no expenses found!!")
                
                 else:
                     for expense in expenses:
                         print("name:", expense["name"])
                         print("amount:", expense["amount"])
                         print("category:",expense["category"])

                         print("Total expenses:", len(expenses))
                         print("total amount spent:", total_expense)
                         print("remaning budget:", budget-total_expense)
  
             case 3:
                #here yo can search your expense guys
                search_name = input("enter your expense name:\n")
                found = False

                for expense in expenses:
                    if expense["name"].lower() == search_name.lower():
                        print("expense found!")
                        print("name:", expense["name"])
                        print("amount",expense["amount"])
                        print("category:", expense["category"])

                        found = True

                if found == False:
                    print("expense not found!")

             case 4:
                up_amount = float(input("enter the amount you want to update"))
                budget = up_amount
                print("your budget is updated successfully")

             case 5:
                #if u want to delete your expense

                delete = input("enter the expense you want to delete ")
                found = False
     
                for expense in expenses:
                    if expense["name"].lower() == delete.lower():
                        expenses.remove(expense)
                        total_expense -= expense["amount"]

                        print("budget deleted successfully")

                        found = True
                        break
                if found == False:
                        print("expense not found")


             case 6:
                    #here u can check your monthly expense
                    monthly_expense = 0

                    for expense in expenses:
                        monthly_expense += expense["amount"]
                        print("here is your total monthly expense:", monthly_expense)


             case 7:
                #here u can check your monthly
                        category_report = {}

                        for expense in expenses:

                            category = expense["category"]
                            amount = expense["amount"]

                            if category in category_report:
                                category_report[category] += amount

                            else:
                                category_report[category] = amount

                        print("Here is your entire category report:")

                        for category, amount in category_report.items():
                            print(category, ":", amount)

             case 8:
                #here you find the budget alert if budget is less then 100
                remaning_budget = budget - total_expense
                if (remaning_budget <= 200):
                        notification.notify("ALERT !! budget is Too Low ")
                        notification.notify("remaning budget",remaning_budget)
                    
                else:
                        notification.notify("hey Enjoy Your Added Budget !!")
                        notification.notify("remaning budget:",remaning_budget)
                    
             case 9: 
                    print("here is your expense and you are going to expense this into csv")
                    if len(expenses) == 0:
                        print("Sorry !! No expense Found !!")

                    else:
                        with open("expense.csv" , "w" , newline ="") as file:
                            writer = csv.DictWriter(
                                    file,
                                    fieldnames=["name","amount","category","date"]
                            )
                            writer.writeheader()
                            writer.writerows(expenses)
                            print("your expense successfully exported")
             case 10:
                print("Expense Visualaization")
                if len(expenses) == 0:
                    print("no expense Found")

                else:
                    category_report = {}

                    for expense in expenses:
                        category = expense["category"]
                        amount = expense["amount"]

                        if category in category_report:
                                category_report[category] += amount

                        else:
                                category_report[category] = amount

                    categories = list(category_report.keys())
                    amounts = list(category_report.values())

                    plt.pie(amounts,labels=categories , autopct = "%1.1f%%")
                    plt.title("Your Expense Distribution")
                    plt.show()
                    break



             case 11:
                print("Thank You for visiting our CLI based expense tracker")
                break




                                


                    
                        

 
    



      
   