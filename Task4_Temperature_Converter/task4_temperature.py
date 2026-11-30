def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


print("Temperature Converter")

while True:
    print("\n1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Exit")

    choice = input("Choose an option (1-3): ").strip()

    if choice == "3":
        print("Goodbye!")
        break

    if choice not in ("1", "2"):
        print("Invalid option. Try again.")
        continue

    try:
        temp = float(input("Enter temperature: "))
    except ValueError:
        print("Please enter a number.")
        continue

    if choice == "1":
        result = celsius_to_fahrenheit(temp)
        print(f"{temp} °C = {result:.2f} °F")
    else:
        result = fahrenheit_to_celsius(temp)
        print(f"{temp} °F = {result:.2f} °C")