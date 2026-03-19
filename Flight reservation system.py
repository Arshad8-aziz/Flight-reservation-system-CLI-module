users = {}
cashiers = {}
flights = {
    "AI203": {"from": "Chennai", "to": "Mumbai", "available_seats": 0},
    "AI404": {"from": "Chennai", "to": "Delhi", "available_seats": 4},
    "AI550": {"from": "Chennai", "to": "Bangalore", "available_seats": 6}
}
tickets = {}
ticket_counter = 100
current_user = None

def signup () :
    while True :
        print ("_____Enter your details to Sign Up_____\n")
        name = input("Name :")
        username = input ("User Name :")
        if username not in users :
            password = input("Password :")
            phone = input("Phone :")
            email = input("Email :")
            users[username] = {"name": name,"password": password,"phone": phone,"email": email}
            print("Signup successful! Please sign in to get passenger services.")
            print("\n")
            break
            
        else :
            print("Username already exists. Please try another username...")
            print("\n")

def check_availability ():    
    print(f"{'Flight Number':<15}{'From':<12}{'To':<12}{'Seats'}")

    for flight, details in flights.items():
        print(f"{flight:<15}{details['from']:<12}{details['to']:<12}{details['available_seats']}")
    print("\n")
        
def book_ticket ():
    check_availability ()
    while True :
        choice = input("Enter the flight number you want to book : ").upper()
        if choice not in flights:
            print("Flight number not found,Please enter only the available flight number")
        else :
            if flights[choice]["available_seats"] > 0 :
                global ticket_counter
                ticket_counter += 1
                ticket_id = f"T{ticket_counter}"
                flights[choice]["available_seats"] -= 1
                tickets[ticket_id] = {"username":current_user,"ticket":ticket_id,"flight":choice,"status":"pending"}
                print ("Your tickect has been booked succefully...\n","Returning to the passenger service menu")
                print ("Your ticket details : ",tickets[ticket_id])
                print("\n")
                break
            else :
                print ("Seat is fully occupied...\n","Returning to the passenger service menu" )
                print("\n")
                break

def cancel_ticket_passenger () :
    while True:
        ticket_id = input("Enter your Ticket id : ").upper()
        if ticket_id in tickets :
            if tickets[ticket_id]["username"] == current_user :
                if tickets[ticket_id]["status"] == "pending" :
                    flight_number = tickets[ticket_id]["flight"] 
                    flights[flight_number]["available_seats"] += 1
                    tickets[ticket_id]["status"] = "cancelled"
                    print ("Ticket Cancelled Successfully")
                    print("\n")
                    break
                else:
                    print("Ticket is already approved or cancelled , You cannot cancel it.")
                    print("\n")
                    break
            else :
                print ("User name not matched to the Ticket")
                print("\n")
        else :
            print("Ticket not found,Enter a valid ticket id")
            print("\n")

def check_status():
    print(f"{'Ticket Id':<15}{'Flight':<12}")
    found = False
    for i in tickets:
        if tickets[i]["username"] == current_user:
            print(f"{i:<15}{tickets[i]['flight']:<12}")
            found = True
    if not found:
        print("You have no booked tickets.")
        print("\n")
        return

    while True :
        ticket_id = input("Enter your ticket id : ").upper()
        if ticket_id in tickets :
            if tickets[ticket_id]["username"] == current_user :
                print("Your Ticket Status is : ",tickets[ticket_id]["status"])
                print("\n")
                break
            else : 
                print ("Username not matched to the Ticket")
                print("\n")
        else : 
            print("Ticket not found,Enter a valid ticket")
            print("\n")

def passenger_service_menu():
    while True :
        print ("____PASSENGER SERVICES____\n")
        print ("1. Check Availability")
        print ("2. Book Ticket")
        print ("3. Cancel Ticket")
        print ("4. Status Checking")
        print ("5. Exit")        
        while True:
            try:
                choice = int(input("Enter your choice: "))
                print("\n")
                break   
            except:
                print("Invalid input! Please enter a number.")
        
        if choice == 1 :
            check_availability()
        elif choice == 2 :
            book_ticket()
        elif choice == 3 :
            cancel_ticket_passenger()
        elif choice == 4 :
            check_status()
        elif choice == 5 :
            print ("Returning to previous menu")    
            break
        else:
            print("Invalid choice")
            print("\n")

def signin () :
    print ("_____Enter your details to Sign In_____\n")
    while True:
        
        username = input ("User Name :")
        if username in users :
            password = input("Password :")
            if password == users[username]["password"] :
                print ("Sign in succesfull")
                print("\n")
                global current_user
                current_user = username
                passenger_service_menu()
                break
            else :
                print ("Incorrect Password,Try again")
                print("\n")
                
        else :
            print("No account found in this username, Please signup to create account...")
            print("\n")
            break

def passenger_menu () :
    while True :
        print ("____WELCOME____\n")
        print ("1. Sign Up ")
        print ("2. Sign In")
        print ("3. Exit")
        
        while True:
            try:
                choice = int(input("Enter your choice: "))
                print("\n")
                break   
            except:
                print("Invalid input! Please enter a number.")

        if choice == 1 :
            signup()
        elif choice == 2 :
            signin()
        elif choice == 3 :
            print ("Returning to the main menu...")
            break
        else:
            print("Invalid choice")
            print("\n")

def approve_tickets () :  
    print(f"{'Ticket Id':<15}{'username':<12}{'Flight Number':<15}{'Status'}")
    found = False
    for i in tickets :
        if tickets[i]["status"] == "pending" :
            print(f"{i:<15}{tickets[i]['username']:<12}{tickets[i]['flight']:<15}{tickets[i]['status']}")
            found = True
    if found == False :
            print((f"{'-':<15}{'-':<12}{'-':<15}{'-'}"))
            print()
            print("No pendings")   
            print("\n")
            return
    while True:
        print()
        ticket_id = input("Enter the ticket id :").upper()
        if ticket_id in tickets:
            if tickets[ticket_id]["status"] == "pending" :
                tickets[ticket_id]["status"] = "approved"
                print("Ticket Approved Successfully")
                print("\n")
                break
            else :
                print("Ticket status is not in pending")
                print("\n")
        else :
            print("Ticket not found,Enter a valid ticket id")
            print("\n")

def cancel_ticket_cashier ():
    if tickets == {} :
        print("No tickets booked yet")
        print("\n")
    else:
        print(f"{'Ticket Id':<15}{'username':<12}{'Flight Number':<15}{'Status'}")
        for i in tickets:
            print(f"{i:<15}{tickets[i]['username']:<12}{tickets[i]['flight']:<15}{tickets[i]['status']}")
        while True :
            print()
            ticket_id = input("Enter the ticket id :").upper()
            if ticket_id in tickets :
                status = tickets[ticket_id]["status"]
                if status == "cancelled" :
                    print ("Ticket is already cancelled")
                    print("\n")
                    break
                else :
                    tickets[ticket_id]["status"] = "cancelled"
                    flight_number = tickets[ticket_id]["flight"]
                    flights[flight_number]["available_seats"] += 1
                    print("ticket cancelled successfully")
                    print("\n")
                    break
            else :
                print("Ticket not found,Enter a valid ticket id")
                print("\n")


def cashier_menu ():
    while True :
        print ("1. Approve ticket ")
        print ("2. Cancel ticket")
        print ("3. Exit")
        
        while True:
            try:
                choice = int(input("Enter your choice: "))
                print("\n")
                break   
            except:
                print("Invalid input! Please enter a number.")

        if choice == 1 :
            approve_tickets()
        elif choice == 2 :
            cancel_ticket_cashier ()
        elif choice == 3 :
            print ("Returning to the main menu...")
            break
        else:
            print("Invalid choice")
            print("\n")

def main_menu () :
    while True :
        print ("Flight Reservation System\n")
        print ("1.Passenger")
        print ("2.Cashier")
        print ("3.Exit\n")
        
        while True:
            try:
                choice = int(input("Enter your choice: "))
                print("\n")
                break   
            except:
                print("Invalid input! Please enter a number.")
        
        if choice == 1 :
            passenger_menu()
        elif choice == 2 :
            cashier_menu()
        elif choice == 3 :
            print ("Thank you for using our system\n      Have a good day 😌")
            break
        else:
            print("Invalid choice")
            print("\n")
main_menu()