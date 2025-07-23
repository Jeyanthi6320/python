def authenticate(username, password):
    try:
        with open("user.txt", "r") as file:
            for line in file:
                user, pwd = line.strip().split(",")
                if username == user and password == pwd:
                    return True
        return False
    except:
        print("Error: Cannot open users.txt file.")
        return False

for i in range(3):
    uname = input("Enter username: ")
    pword = input("Enter password: ")

    if authenticate(uname, pword):
        print("Login successful!")
        break
    else:
        print("Invalid credentials. Try again.")

else:
    print("3 attempts over. Access denied.")
