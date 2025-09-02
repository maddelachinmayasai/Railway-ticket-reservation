# Railway Ticket Booking Program

class Train:
    def __init__(self, number, name, source, destination, seats, fare):
        self.number = number
        self.name = name
        self.source = source
        self.destination = destination
        self.seats = seats
        self.fare = fare

    def display(self):
        print(f"{self.number} | {self.name} | {self.source} -> {self.destination} | "
              f"Seats: {self.seats} | Fare: ₹{self.fare}")

# Train database
trains = [
    Train(101, "Express A", "Hyderabad", "Delhi", 50, 1200),
    Train(102, "Express B", "Hyderabad", "Mumbai", 60, 900),
    Train(103, "Express C", "Delhi", "Kolkata", 40, 1500),
    Train(104, "Express D", "Chennai", "Bangalore", 70, 600),
]

def search_trains(source, destination):
    found = []
    for train in trains:
        if train.source.lower() == source.lower() and train.destination.lower() == destination.lower():
            found.append(train)
    return found

def book_ticket(train_no, passenger_name):
    for train in trains:
        if train.number == train_no:
            if train.seats > 0:
                train.seats -= 1
                print("\n Ticket Booked Successfully!")
                print("----- Ticket Details -----")
                print(f"Passenger Name : {passenger_name}")
                print(f"Train No       : {train.number}")
                print(f"Train Name     : {train.name}")
                print(f"From           : {train.source}")
                print(f"To             : {train.destination}")
                print(f"Fare           : ₹{train.fare}")
                print("--------------------------\n")
                return
            else:
                print(" Sorry, No seats available.")
                return
    print(" Train not found!")

while True:
    print("===== Railway Ticket Booking System =====")
    print("1. View All Trains")
    print("2. Search Train")
    print("3. Book Ticket")
    print("4. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nAvailable Trains:")
        for train in trains:
            train.display()
        print()

    elif choice == "2":
        src = input("Enter Source: ")
        dest = input("Enter Destination: ")
        results = search_trains(src, dest)
        if results:
            print("\nTrains Found:")
            for train in results:
                train.display()
        else:
            print(" No trains found for this route.")
        print()

    elif choice == "3":
        try:
            train_no = int(input("Enter Train Number: "))
            name = input("Enter Passenger Name: ")
            book_ticket(train_no, name)
        except ValueError:
            print(" Invalid Input. Try again.\n")

    elif choice == "4":
        print("Thank you for using Railway Ticket Booking System 🚆")
        break

    else:
        print("Invalid Choice! Try again.\n")

