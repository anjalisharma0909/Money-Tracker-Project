# Money Tracker Project

expenses = [] #ist of epenses in form of dictionary
print("Welcome to the Money Tracker App : kharcha kam kiya kro")

while True:
    print("======MENU======")
    print("1. Add Expenses")
    print("2. View All Expenses")
    print("3. View Total Expenses")
    print("4. Exit")


    choice = input("Enter your choice: ")

    #Add Expenses

    if(choice == '1'):
        date = input("On which date did you spend the money? : ")
        Category = input("What was the category of the expense? (food , Travel, Makeup, Book) : ")
        Description = input("Give me details : ")
        amount = input("Enter the amount:")
        
        expense = {
            "date": date,
            "category": Category,
            "description": Description,
            "amount": amount
        }
        expenses.append(expense)
        print("Expense added successfully!")

#View All Expenses
    elif(choice == '2'):
        if(len(expenses) == 0):
            print("No expenses Added. Go spend the mpney first")
        else:
            print("====All Expenses====")
            count = 1
            for eachspend in expenses:
               print(f"spend num{count} -> {eachspend['date']}, {eachspend['category']} , {eachspend['description']} , {eachspend['amount']} ")
               count = count + 1

#View Total Spending
    elif(choice == 3):
          total= 0
          for eachspend in expenses:
                total = total + eachspend["amount"]

          print("\n TOTAL Spending =",total)  

#Exit                     
    elif(choice == 4):
          print("Thank you for using the Money Tracker App")
          break
    
    else:
        print("Invalid choice. Please try again.")