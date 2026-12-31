import sys

def division(num1, num2):
    result = (num1 / num2)
    return result

def main():

    if(len(sys.argv) == 1):
        print("Unable to process: no arguments were provided")
        print("Use --h for help")
        print("Use --u for usage information")
        return None

    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("To perform division, enter two numbers separated by a space")
            print(f"Example: python {sys.argv[0]} 21 7")
            return None
        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print(f"Usage: python {sys.argv[0]} <number1> <number2>")
            print("First argument: any integer")
            print("Second argument: any integer except 0")
            return None
        else:
            print("Invalid flag. Use either --h or --u")
            return None

    if(len(sys.argv) != 3):
        print("Invalid number of arguments")
        return None

    print("-" * 28)
    print("FicusTech Automation System")
    print("-" * 28)
    num1 = int(sys.argv[1])
    num2 = int(sys.argv[2])

    result = division(num1, num2)
    print(f"The result of the division is {result}")

    print("-" * 28)
    print("Thank you")
    print("-" * 28)

if __name__ == "__main__":
    main()
