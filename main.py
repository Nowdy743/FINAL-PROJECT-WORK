from models import Hotel
from billing import calculate_bill
from utils import format_currency, is_valid_room

hotel = Hotel()

while True:
    print("\n--- AKWAABA HOTEL MANAGEMENT SYSTEM ---")
    print("1. Check Room Availability")
    print("2. Check In")
    print("3. Check Out")
    print("4. Calculate Bill")
    print("5. Exit")

    choice = input("Select option: ")

    if choice == "1":
        room = int(input("Enter room number: "))
        if is_valid_room(room, hotel.rooms):
            print(hotel.check_availability(room))
        else:
            print("Invalid room number.")

    elif choice == "2":
        room = int(input("Enter room number to check in: "))
        print(hotel.check_in(room))

    elif choice == "3":
        room = int(input("Enter room number to check out: "))
        print(hotel.check_out(room))

    elif choice == "4":
        price = float(input("Enter price per night: "))
        nights = int(input("Enter number of nights: "))
        bill = calculate_bill(price, nights)

        print("\n--- BILL SUMMARY ---")
        print("Subtotal:", format_currency(bill["subtotal"]))
        print("VAT (15%):", format_currency(bill["vat"]))
        print("Tourism Levy (1%):", format_currency(bill["tourism_levy"]))
        print("TOTAL:", format_currency(bill["total"]))

    elif choice == "5":
        print("Thank you for using Akwaaba Hotel System 🇬🇭")
        break

    else:
        print("Invalid choice.")