def validate_input(value):
    if value < 0 or value > 1023:
        print("Value out of range! Setting to 0.")
        return 0
    return value