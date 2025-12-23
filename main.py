from dish import Dishes

def Restaurant_app():
    print("Welcome to Jollof Wars POS Restaurant")

    orders = []  

    while True:
        print(" Food Menu")
        print("1. Jollof Rice - GHS 50")
        print("2. Waakye - GHS 40")
        print("3. End Day")

        choice = input("Select option: ")

        if choice == "1":
            orders.append(Dishes("Jollof Rice", 50, "Hot"))
            print("Jollof Rice added to your order")

        elif choice == "2":
            orders.append(Dishes("Waakye", 40, "Medium"))
            print("Waakye added to your order")

        elif choice == "3":
            print(" Todays Sales Report ")
            total = 0

            for item in orders:
                print(item.name, "-", item.price)
                total += item.price

            print("Total revenue for today: GHS", total)
            print("Order Systems closing, Have a nice day")
            break

        else:
            print("Invalid choice, please try again")
