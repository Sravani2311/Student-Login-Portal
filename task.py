#Student Login Portal
username = input("Enter your username: ")
password = input("Enter your password: ")
if username == "student" and password == "1234":
    print("Login successful!")
    
    while True:
        print("==MENU==")
        print("1. View Profile")
        print("2. Change Password")
        print("3. Logout")
        
        choice = int(input("Enter your choice: "))
        match choice:
            case 1: 
                print("Welcome to your profile!")
                marks = int(input("Enter Your Marks: "))
                if marks >= 90:
                    print("Gold Student")
                elif marks >= 75:
                    print("Silver Student")
                elif marks >= 50:
                    print("Bronze Student")
                else:
                    print(" you are not eligible for a medal")
            case 2:
                print("change password")
                new_password = input("Enter your new password: ")
                password = new_password
                print("Password changed successfully!")
            case 3:
                print("Logging out...")
                break
            case _ :
                print("Invalid choice. Please try again.")
        
        # marks = int(input("Enter Your Marks: "))
        # if marks >= 90:
        #     print("Gold Student")
        # elif marks >= 75:
        #     print("Silver Student")
        # elif marks >= 50:
        #     print("Bronze Student")
        # else:
        #     print(" you are not eligible for a medal")
else:
    print("Invalid username or password.")

