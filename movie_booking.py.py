# Movie Ticket Booking System using Strings

print("==== Welcome to Movie Ticket Booking System ====\n")

# Movie list
movie1 = "Leo"
movie2 = "Jailer"
movie3 = "Vikram"

print("Available Movies:")
print("1.", movie1)
print("2.", movie2)
print("3.", movie3)

choice = input("\nEnter movie name you want to watch: ")

if choice == movie1 or choice == movie2 or choice == movie3:

    name = input("Enter your name: ")
    seats = input("Enter number of tickets: ")
    time = input("Enter show time (Morning/Afternoon/Night): ")

    print("\n===== Booking Confirmed =====")
    print("Customer Name :", name)
    print("Movie Name :", choice)
    print("Show Time :", time)
    print("Number of Tickets :", seats)

    price = int(seats) * 150
    print("Total Price : ₹", price)

    print("\nEnjoy the Movie! 🍿")

else:
    print("\nSorry! Movie not available.")
