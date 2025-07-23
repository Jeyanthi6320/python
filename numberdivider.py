while True:
    user_input = input("Enter a number to divide by 100 : ")
    
    try:
        number = int(user_input) 
        result = 100 / number
        print(f"divided by {number} is {result}")
    
    except ValueError:
        print("Invalid input! ")
    
    except ZeroDivisionError:
        print("number Can't divide by zero")
    