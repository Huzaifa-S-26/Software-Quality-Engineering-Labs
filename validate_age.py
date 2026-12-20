def validate_age(age):
    return 18 <= age <= 60

test_values = [0, 25, 75, 17, 18, 19, 59, 60, 61, -5]

for value in test_values:
    print(value, "Accepted" if validate_age(value) else "Error")
