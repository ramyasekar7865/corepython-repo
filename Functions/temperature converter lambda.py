celsius_to_fahrenheit=lambda celsius:(celsius*9/5)+32
fahrenheit_to_celsius=lambda fahrenheit:(fahrenheit-32)*5/9
print("1.Celsius to Fahrenheit")
print("2.Fahrenheit to Celsius")
choice=input("Enter your choice(1/2):")
if choice=='1':
    celsius=float(input("Enter temperature in Celsius:"))
    print("Temperature in Fahrenheit:",celsius_to_fahrenheit(celsius))
elif choice=='2':
    fahrenheit=float(input("Enter temperature in Fahrenheit:"))
    print("Temperature in Celsius:",fahrenheit_to_celsius(fahrenheit))
else:
    print("Invalid choice")
    