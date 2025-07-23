# convert the unit converter

def kg_pound(kg):
    return kg * 2.2

def pound_kg(lb):
    return lb / 2.2

def liter_gallon(liter):
    return liter * 0.26

def gallon_liter(gal):
    return gal / 0.26

def meter_mile(m):
    return m * 0.00062

def mile_meter(mi):
    return mi / 0.00062

while True:
    print("\n--- Unit Converter ---")
    print("1. KG to Pound")
    print("2. Pound to KG")
    print("3. Liter to Gallon")
    print("4. Gallon to Liter")
    print("5. Meter to Mile")
    print("6. Mile to Meter")

    choice = input("Choose your choice : ")

    if choice == "1":
        value = float(input("Enter KG: "))
        print("Pounds:", kg_pound(value))
    elif choice == "2":
        value = float(input("Enter Pounds: "))
        print("KG:", pound_kg(value))
    elif choice == "3":
        value = float(input("Enter Liters: "))
        print("Gallons:", liter_gallon(value))
    elif choice == "4":
        value = float(input("Enter Gallons: "))
        print("Liters:", gallon_liter(value))
    elif choice == "5":
        value = float(input("Enter Meters: "))
        print("Miles:", meter_mile(value))
    elif choice == "6":
        value = float(input("Enter Miles: "))
        print("Meters:", mile_meter(value))
    else:
        print("exit")
        break
