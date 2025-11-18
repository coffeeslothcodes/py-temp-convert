
print("Hello! This is a simple temperature converter")

def ctof():
    far=(cf*(9/5))+32
    print("The temperature in Farenheit is: ",far) 

def ftoc():
    cel=(fc-32)*(5/9)
    print("The temperature in Celcius is: ",cel) 

while True:
    print("\nEnter 1 to convert temperature from Celcius to Farenheit")
    print("Enter 2 to convert temperature from Farenheit to Celcius")
    print("Enter 3 to exit the program \n")

    choice = input("Enter your choice: ")

    if(choice == "1"):
        cf = float(input("Enter the temperature in Celcius: "))
        ctof()
    elif(choice == "2"):
        fc = float(input("Enter the temperature in Farenheit: "))
        ftoc()
    elif choice == '3':
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid input. Try again...")
