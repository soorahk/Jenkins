try:
    option = int(input("Choose an option: \n 1. Decimal to Binary \n 2. Binary to Decimal\n Option: "))

    if option < 1 or option > 2:
        raise ValueError("Invalid option selected")

    if option == 1:
        decimal_number = int(input("Input your decimal number:\nDecimal: "))
        binary_representation = bin(decimal_number)[2:]
        print(f"Binary: {binary_representation}")

    elif option == 2:
        binary_number = input("Input your binary number:\nBinary: ")
        decimal_value = int(binary_number, 2)
        print(f"Decimal: {decimal_value}")

except ValueError:
    print("Please choose a valid option")
