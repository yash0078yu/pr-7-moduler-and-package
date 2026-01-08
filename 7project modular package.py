import datetime as dt
import time
import math
import random
import uuid
import string

def date_time_section():
    while True:
        print("\n--- Date & Time Menu ---")
        print("1. Show current date-time")
        print("2. Find days between two dates")
        print("3. Display date in custom format")
        print("4. Simple stopwatch")
        print("5. Timer countdown")
        print("6. Go back")

        choice = input("Select option: ")

        if choice == "1":
            now = dt.datetime.now()
            print("Now:", now)

        elif choice == "2":
            d1 = dt.datetime.strptime(input("Enter start date (YYYY-MM-DD): "), "%Y-%m-%d")
            d2 = dt.datetime.strptime(input("Enter end date (YYYY-MM-DD): "), "%Y-%m-%d")
            print("Total days:", abs((d2 - d1).days))

        elif choice == "3":
            fmt = input("Enter format (eg %d/%m/%Y): ")
            print("Formatted:", dt.datetime.now().strftime(fmt))

        elif choice == "4":
            input("Press Enter to START")
            start = time.time()
            input("Press Enter to STOP")
            print("Time taken:", round(time.time() - start, 2), "seconds")

        elif choice == "5":
            t = int(input("Enter seconds: "))
            while t > 0:
                print(t)
                time.sleep(1)
                t -= 1
            print("Countdown finished")

        elif choice == "6":
            break

def math_section():
    while True:
        print("\n--- Math Menu ---")
        print("1. Find factorial")
        print("2. Calculate compound amount")
        print("3. Sin & Cos value")
        print("4. Circle area")
        print("5. Go back")

        choice = input("Select option: ")

        if choice == "1":
            num = int(input("Enter number: "))
            print("Factorial =", math.factorial(num))

        elif choice == "2":
            p = float(input("Principal: "))
            r = float(input("Rate (%): "))
            t = float(input("Time: "))
            total = p * pow((1 + r / 100), t)
            print("Final Amount =", round(total, 2))

        elif choice == "3":
            deg = float(input("Enter angle: "))
            rad = math.radians(deg)
            print("Sin =", round(math.sin(rad), 3))
            print("Cos =", round(math.cos(rad), 3))

        elif choice == "4":
            radius = float(input("Radius: "))
            print("Area =", round(math.pi * radius * radius, 2))

        elif choice == "5":
            break

def random_section():
    while True:
        print("\n--- Random Generator ---")
        print("1. Random number")
        print("2. Random values list")
        print("3. Password generator")
        print("4. OTP generator")
        print("5. Go back")

        choice = input("Select option: ")

        if choice == "1":
            print("Random:", random.randrange(10, 500))

        elif choice == "2":
            print("List:", [random.randint(1, 100) for _ in range(5)])

        elif choice == "3":
            size = int(input("Password length: "))
            chars = string.ascii_letters + string.digits + "@#"
            pwd = "".join(random.choice(chars) for _ in range(size))
            print("Password:", pwd)

        elif choice == "4":
            print("OTP:", random.randint(111111, 999999))

        elif choice == "5":
            break

def uuid_section():
    print("Unique ID:", uuid.uuid1())

def file_section():
    while True:
        print("\n--- File Handling ---")
        print("1. Create file")
        print("2. Write file")
        print("3. Read file")
        print("4. Add data to file")
        print("5. Go back")

        choice = input("Select option: ")

        if choice == "1":
            fname = input("File name: ")
            open(fname, "w")
            print("File created")

        elif choice == "2":
            fname = input("File name: ")
            content = input("Enter text: ")
            with open(fname, "w") as f:
                f.write(content)
            print("Data saved")

        elif choice == "3":
            fname = input("File name: ")
            with open(fname, "r") as f:
                print(f.read())

        elif choice == "4":
            fname = input("File name: ")
            content = input("Enter text: ")
            with open(fname, "a") as f:
                f.write("\n" + content)
            print("Data added")

        elif choice == "5":
            break

def module_info():
    mod = input("Enter module name: ")
    try:
        m = __import__(mod)
        print(dir(m))
    except:
        print("Invalid module")

def start_program():
    while True:
        print("\n==============================")
        print("  PYTHON UTILITY MANAGER (PR-7)")
        print("==============================")
        print("1. Date & Time Tools")
        print("2. Math Tools")
        print("3. Random Tools")
        print("4. UUID Generator")
        print("5. File Handling")
        print("6. Module Information (dir)")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            date_time_section()
        elif choice == "2":
            math_section()
        elif choice == "3":
            random_section()
        elif choice == "4":
            uuid_section()
        elif choice == "5":
            file_section()
        elif choice == "6":
            module_info()
        elif choice == "7":
            print("Program terminated")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    start_program()
