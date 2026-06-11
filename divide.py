def divide():
    try:
        dividend = float(input("Enter the dividend (numerator): "))
        divisor = float(input("Enter the divisor (denominator): "))

        if divisor == 0:
            print("Error: Cannot divide by zero.")
            return

        result = dividend / divisor
        print(f"\n{dividend} ÷ {divisor} = {result}")

    except ValueError:
        print("Error: Please enter valid numbers.")

divide()