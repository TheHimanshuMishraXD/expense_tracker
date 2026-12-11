# # here we begin the project 

# print("----------welcome TO Your Expense Tracker - By Himanshu--------------")
# print("1. Add Expense " , "2.View All expenses"  , "3. Search Expense" , "4. Update Income" , "5. Delete Expense" , "6. Monthly Expense" , "7. Category Report" , "8. Exit")
# budget = int(input("Enter Your Today's Budget:\n"))
# total_expense = 0
# expenses = []
# while True:
#     choices = {1: "Add Expense" , 2: "View All Expense" , 3: "Search Expense" , 4:"Update Income" , 5:"Delete Expense" , 6: "Monthly Expense" , 7: "Category Report" , 8: "Exit"  }
#     choice = int(input("enter your choice"))
#     match choice:
#             case 1:
#                 #here you add your expense
#                 name = input("enter your name:\n")
#                 amount = float(input("enter your amount:\n"))
#                 category = input("enter your category:\n")
#                 expense = {
#                     "name" : name,
#                     "amount" : amount,
#                     "category" : category
#                 }
#                 expenses.append(expense)
#                 total_expense += amount

#                 #print(expense)

#                 print("expenses added successfully")
#                 #break;

#             case 2:
#                 #here you show your all expense
#                 #print(expenses)
#                 if len(expenses) == 0:
#                     print("no expenses found!!")
                
#                 else:
#                     for expense in expenses:
#                         print("name:", expense["name"])
#                         print("amount:", expense["amount"])
#                         print("category:",expense["category"])
                        


    




# here we begin the project

print("---------- Welcome TO Your Expense Tracker - By Himanshu ----------")

budget = int(input("Enter Your Today's Budget:\n"))

total_expense = 0
expenses = []

while True:

    print("\n1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expense")
    print("4. Update Income")
    print("5. Delete Expense")
    print("6. Monthly Expense")
    print("7. Category Report")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    match choice:

        case 1:
            # Add Expense

            name = input("Enter your name:\n")
            amount = float(input("Enter your amount:\n"))
            category = input("Enter your category:\n")

            expense = {
                "name": name,
                "amount": amount,
                "category": category
            }

            expenses.append(expense)
            total_expense += amount

            print("Expense added successfully!")

        case 2:
            # View All Expenses

            if len(expenses) == 0:
                print("No expenses found!")

            else:
                for expense in expenses:
                    print("\nName:", expense["name"])
                    print("Amount:", expense["amount"])
                    print("Category:", expense["category"])
                    print("------------------------")

                print("Total Expenses:", len(expenses))
                print("Total Amount Spent:", total_expense)
                print("Remaining Budget:", budget - total_expense)

   