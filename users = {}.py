

# def signup () :
#     while True :
#         print ("_____Enter your details to proceed_____\n")
#         name = input("Name :")
#         username = input ("User Name :")
#         if username not in users :
#             password = input("Password :")
#             phone = input("Phone :")
#             email = input("Email :")
#             users[username] = {"name": name,"password": password,"phone": phone,"email": email}
#             print("Signup successful! Please sign in.")
#             break

#         else :
#             print("Username already exists. Please try another username...")
# print(users)
# signup()

# def signin () :
#     print ("_____Enter your details to Sign In_____\n")
#     name = input("Name :")
#     username = input ("User Name :")
#     if username in users :
#         password = input("Password :")


# def signin () :
#     print ("signin")

# users = {'arsh10': {'name': 'Arshad', 'password': '123', 'phone': '9080765533', 'email': 'arsh@email.com'}}
# def signin () :
#     print ("_____Enter your details to Sign In_____\n")
#     while True:
#         name = input("Name :")
#         username = input ("User Name :")
#         if username in users :
#             password = input("Password :")
#             if password == users[username]["password"] :
#                 print ("Sign in succesfull")
#                 break
#             else :
#                 print ("Incorrect Password,Try again")
#                 # passenger_service_menu()
#         else :
#             print("No account found in this username, Please signup to create account...")
#             break
# signin()

# flights = {
#     "AI203": {"from": "Chennai", "to": "Mumbai", "available_seats": 50},
#     "AI404": {"from": "Chennai", "to": "Delhi", "available_seats": 40},
#     "AI550": {"from": "Chennai", "to": "Bangalore", "available_seats": 60}
# }
# print(f"{'Flight Number':<15}{'From':<12}{'To':<12}{'Seats'}")

# for flight, details in flights.items():
    # print(f"{flight:<15}{details['from']:<12}{details['to']:<12}{details['available_seats']}")


# flights["AI203"]["available_seats"] -= 2

# print(f"{'Flight Number':<15}{'From':<12}{'To':<12}{'Seats'}")

# for flight, details in flights.items():
#     print(f"{flight:<15}{details['from']:<12}{details['to']:<12}{details['available_seats']}")

# print ("Seat is fully occupied...\n","Returning to the passenger service menu" )


tickets = {'T101': {'username': 'qwe', 'ticket': 'T101', 'flight': 'AI404', 'status': 'Approved'}}


# current_user = "qwe"
# def cancel_ticket_passenger () :
#     ticket_id = input("Enter your Ticket id : ")
#     username = input("enter your user name : ")
#     current_user = username
#     if ticket_id in tickets :
#         if tickets[ticket_id]["username"] == username :
#             if tickets[ticket_id]["status"] == "pending" :
#                 print ("Ticket cancelled")
#             else:
#                 print("Ticket is already approved , You can't cancel your ticket")
#         else :
#             print ("user name not matched to the Ticket")
#     else :
#         print("Ticket not found")

# cancel_ticket_passenger()

# def check_status():
#     ticket_id = input("Enter your ticket id : ")
#     if ticket_id in tickets :
#         if tickets[ticket_id]["username"] == current_user :
#             print("Your ticket status is :",tickets[ticket_id]["status"])
# check_status()

tickets = {'T101': {'username': 'qwe', 'ticket': 'T101', 'flight': 'AI404', 'status': 'Approved'},
           'T102': {'username': 'asd', 'ticket': 'T102', 'flight': 'AI550', 'status': 'pending'},
           'T103': {'username': 'dsa', 'ticket': 'T103', 'flight': 'AI404', 'status': 'Cancelled'},
           'T104': {'username': 'ewq', 'ticket': 'T104', 'flight': 'AI550', 'status': 'pending'}
           }

def approve_tickets () :  
    print(f"{'Ticket Id':<15}{'username':<12}{'Flight Number':<12}{'Status'}")
    found = False
    for i in tickets :
        if tickets[i]["status"] == "pending" :
            print (i,tickets[i]["username"],tickets[i]["flight"],tickets[i]["status"])
            found = True
    if found == False :
            print("No pendings")   
    
    ticket_id = input("Enter the ticket id :")
    if ticket_id in tickets:
        if tickets[ticket_id]["status"] == "pending" :
            tickets[ticket_id]["status"] = "approved"
            print("Ticket Approved Successfully")
        else :
             print("Ticket status is not in pending")
    else :
         print("Ticket not found")



        
            
approve_tickets()


asd 21
qwe 123
tre 543