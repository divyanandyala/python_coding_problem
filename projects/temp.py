#temp


def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9


def celsius_to_kelvin(c):
    return c + 273.15


def kelvin_to_celsius(k):
    return k - 273.15


print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")
print("3. Celsius to Kelvin")
print("4. Kelvin to Celsius")

choice = int(input("Enter your choice: "))

temp = float(input("Enter temperature: "))

if choice == 1:
    result = celsius_to_fahrenheit(temp)
    print("Fahrenheit:", result)

elif choice == 2:
    result = fahrenheit_to_celsius(temp)
    print("Celsius:", result)

elif choice == 3:
    result = celsius_to_kelvin(temp)
    print("Kelvin:", result)

elif choice == 4:
    result = kelvin_to_celsius(temp)
    print("Celsius:", result)

else:
    print("Invalid Choice")