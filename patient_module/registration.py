def register_patient(name, age, phone):

    if not name:
        return "Name is required"

    if age <= 0:
        return "Invalid age"

    if len(phone) != 10:
        return "Invalid phone number"

    return "Patient registered successfully"


result = register_patient("Vignesh", 25, "9876543210")

print(result)