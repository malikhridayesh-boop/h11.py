def manual_decimal_to_binary(decimal_number):
    """Converts an integer to binary using successive division by 2."""
    if decimal_number == 0:
        return "0"
    
    binary_digits = ""
    num = abs(decimal_number)
    
    while num > 0:
        remainder = num % 2
        binary_digits = str(remainder) + binary_digits
        num = num // 2
        
    if decimal_number < 0:
        binary_digits = "-" + binary_digits
        
    return binary_digits


def built_in_decimal_to_binary(decimal_number):
    """Converts an integer to binary using Python's native bin() function."""
    binary_string = bin(decimal_number)
    
    if decimal_number < 0:
        return "-" + binary_string.replace("-0b", "")
    return binary_string.replace("0b", "")


def main():
    print("=========================================")
    print("   DECIMAL TO BINARY CONVERTER PROJECT   ")
    print("=========================================")
    
    while True:
        user_input = input("\nEnter an integer (or type 'exit' to quit): ").strip()
        
        if user_input.lower() == 'exit':
            print("Thank you for using the converter. Goodbye!")
            break
            
        try:
            decimal_val = int(user_input)
            
            manual_result = manual_decimal_to_binary(decimal_val)
            built_in_result = built_in_decimal_to_binary(decimal_val)
            
            print(f"Decimal Value: {decimal_val}")
            print(f"Binary (Algorithm Method): {manual_result}")
            print(f"Binary (Built-in Method):  {built_in_result}")
            
        except ValueError:
            print("Invalid input! Please enter a valid whole number.")


if __name__ == "__main__":
    main()