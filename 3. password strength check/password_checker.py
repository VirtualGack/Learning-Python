import os
import sys


def clear_screen():
    # Clear the terminal screen based on the operating system
    if os.name == 'nt':  # For Windows
        os.system('cls')
    else:  # For Linux and macOS
        os.system('clear')
def title():
    print("          ╻ ╻╻┏━┓╺┳╸╻ ╻┏━┓╻  ")
    print("          ┃┏┛┃┣┳┛ ┃ ┃ ┃┣━┫┃  ")
    print("          ┗┛ ╹╹┗╸ ╹ ┗━┛╹ ╹┗━╸  ")
    print("      ┌─┐╶┬╴┌─┐   ┌─╴╷ ╷┌─╴┌─╴╷┌ ")
    print("      └─┐ │ ├┬┘   │  ├─┤├╴ │  ├┴┐")
    print("      └─┘ ╵ ╵└╴   └─╴╵ ╵└─╴└─╴╵ ╵")
    print("..::#~~_-_-_-_-_-_-_-_-_-_-_-_-_~~#::..")
def show_rules():
    show_rules = input("Would you like to see the password rules? (y/n): ")
    while show_rules.lower() not in  ['y', 'n']:
        show_rules = input("Invalid input. Please enter 'y' for yes or 'n' for no.")
    if show_rules.lower() == "y":
        print("Password must meet the following criteria:")
        print("1. At least 8 characters long")
        print("2. Contains at least one uppercase letter")
        print("3. Contains at least one lowercase letter")
        print("4. Contains at least one digit")
        print("5. Contains at least one special character (!@#$%^&*)")
        input("Press Enter to continue...")
    clear_screen()
    title()
def get_password():
    password = input("Please enter a password: ")
    return password
def check_password(password):
    failed_criteria = []

    if len(password) < 8:
        failed_criteria.append("Password must be at least 8 characters long.")
    if not any(char.isupper() for char in password):
        failed_criteria.append("Password must contain at least one uppercase letter.")  
    if not any(char.islower() for char in password):
        failed_criteria.append("Password must contain at least one lowercase letter.")
    if not any(char.isdigit() for char in password):
        failed_criteria.append("Password must contain at least one digit.")
    if not any(char in "!@#$%^&*" for char in password):
        failed_criteria.append("Password must contain at least one special character (!@#$%^&*).")
    return failed_criteria
def validate_password(password, failed_criteria):
    while True:
        failed_criteria = check_password(password)
        if not failed_criteria:
            print("Password is valid.")
            restart = input("Would you like to try another one? (y/n): ")
            while restart.lower() not in  ['y', 'n']:
                restart = input("Invalid input. Please enter 'y' for yes or 'n' for no.")
            if restart.lower() == "y":
                clear_screen()
                title()
                main()
            else:
                print("Take care") 
                input('press enter to close.')
                sys.exit()     
        else:
            print("Password is invalid. Please address the following issues:")
            for criteria in failed_criteria:
                print("-", criteria)
            input("Press Enter to try again...")
            clear_screen()
            title()
            main()
def main():
    password = get_password()
    check_password(password)
    failed_criteria = []
    validate_password(password, failed_criteria)

title()
show_rules()
main()
