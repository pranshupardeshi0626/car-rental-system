def validate_number(value):
    if not value.isdigit():
        raise ValueError("Input must be a number")
