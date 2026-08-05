from datetime import datetime
import re

tkprefix = "VGST-" # sets the prefix for the ticket number

# tknum = 1 # sets the starting number for the ticket - Will increment with each new ticket
with open("tickets.txt", "r") as f: # opens the file "tickets.txt" in read mode
    number = re.findall(r'VGST-(\d+)', f.read()) # uses a regular expression to find all numbers in the file and stores them in a list called "number"
tknum = int(number[-1]) + 1 if number else 1 # sets the ticket number to the last number found in the file plus one, or 1 if no numbers are found

ticket = tkprefix + str(tknum).zfill(5) # combines the prefix and number to create the ticket number with leading zeros (zfill(5) ensures the number is 5 digits long)

now = datetime.now() # gets the current date and time

name = input("your name: ") # prompts the user to enter their name
while not name: # checks if the name input is empty
    print("Name cannot be empty. Please enter your name.") # prints an error message if the name is empty
    name = input("your name: ") # prompts the user to enter their name again

location = input("your location: ") # prompts the user to enter their location
while not location: # checks if the location input is empty
    print("Location cannot be empty. Please enter your location.") # prints an error message if the location is empty
    location = input("your location: ") # prompts the user to enter their location again

device = input("device: ") # prompts the user to enter the device information
while not device: # checks if the device input is empty
    print("Device cannot be empty. Please enter your device.") # prints an error message if the device is empty
    device = input("device: ") # prompts the user to enter their device again

problem = input("problem: ") # prompts the user to enter the problem description
while not problem: # checks if the problem input is empty
    print("Problem cannot be empty. Please enter your problem.") # prints an error message if the problem is empty
    problem = input("problem: ") # prompts the user to enter their problem again

priority = input("priority L/M/H: ") # prompts the user to enter the priority level (L=Low, M=Medium, H=High)
while priority not in ["L", "M", "H"]: # checks if the priority input is valid
    print("Invalid priority level. Please enter L, M, or H.") # prints an error message if the priority is invalid
    priority = input("priority L/M/H: ") # prompts the user to enter the priority level again

email = input("email: ") # prompts the user to enter their email address
while not email: # checks if the email input is empty
    print("Email cannot be empty. Please enter your email.") # prints an error message if the email is empty
    email = input("email: ") # prompts the user to enter their email again

# name = "glorp" # sets a default name to "glorp" for testing purposes
# location = "home" # sets a default location to "home" for testing purposes
# device = "Laptop" # sets a default device type to "Laptop" for testing purposes
# problem = "No problem description provided." # sets a default problem description for testing purposes
# priority = "L" # sets a default priority level to "Low" for testing purposes
# email = "test@test.com" # sets a default email address for testing purposes

open("tickets.txt", "a").write(f"   ~.# {ticket} #.~    \nSubmitted: {now}\nUser: {name}\nEmail: {email}\nLocation: {location}\nDevice: {device}\nPriority: {priority}\n\nProblem: {problem}\n\n") # opens the file "ticket.txt" in append mode and writes the ticket information to it, including the ticket number, submission time, user details, and problem description

print(f"\nTicket: {ticket} Created Successfully!") # prints a confirmation message that the ticket has been created successfully, displaying the ticket number
tknum += 1 # increments the ticket number for the next ticket
finish = input("\nWould you like to create another ticket? (Y/N): ") # prompts the user to indicate whether they would like to create another ticket or not

if finish == "Y" or finish == "y": # checks if the user input is "Y" or "y"
    print("\nRestarting ticket creation process...\n") # prints a message indicating that the ticket creation process is restarting
    exec(open("ticket_logger.py").read()) # executes the code in the "ticket_logger.py" file again to restart the ticket creation process






# print(f"Name: {name}")
# print(f"Location: {location}")
# print(f"Device: {device}")
# print(f"Problem: {problem}")
# print(f"Priority: {priority}")
# print(f"Email: {email}")
