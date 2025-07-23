def save_products():
    file = open("products.txt", "w")  

    for i in range(5):  
        name = input("Enter product name: ")

        price_input = input("Enter product price: ")
        if price_input.replace('.', '', 1):  
            price = int(price_input)  
            file.write(name + "," + str(price) + "\n")
        else:
            print("Invalid price. Skipping this product.")
    
    file.close()
    print("Products saved in products.txt")

save_products()





