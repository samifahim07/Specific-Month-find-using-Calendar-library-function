#Import calendar for work perfectly calendar operation
import calendar 


while True :
    print("\n1. Show Calendar")
    print("2.Exit")

    choice = input("Enter choice : ")

    if choice =='1':
        year = int(input("Enter Year :" ))
        month = int(input("Enter Month : "))

        print("\n", calendar.month(year, month))

    elif choice == '2':

        print("Exit")
        break
    else :
        print("Wrong Choice")