vehicle = input("Enter the vehicle type (car, truck, plane, boat, broomstick): ")
year = input("Enter the year of the vehicle: ")

make = input("Enter the make of the vehicle: ")
model = input("Enter the model of the vehicle: ")
doors = input("Enter the number of doors (2 or 4): ")
roof = input("Enter the type of roof (solid or sun roof): ")
attributes = {"Vehicle type: " + vehicle, "Year: " + year, "Make: " + make, "Model: " + model, "Number of doors: " + doors, "Type of roof: " + roof}

for attribute in attributes:
    print(f"{attribute}")

