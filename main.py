# Smart Lamp Automation Simulation

threshold = 500

print("SMART LAMP SIMULATION")
print("Enter light sensor readings (0-1023)")
print("Type q to exit")

while True:
    value = input("\nEnter LDR reading: ")

    if value.lower() == "q":
        print("Simulation ended")
        break

    try:
        reading = int(value)

        if reading < 0 or reading > 1023:
            print("Enter a value between 0 and 1023")
            continue

        if reading < threshold:
            print("Dark Environment - LAMP ON")
        else:
            print("Bright Environment - LAMP OFF")

    except ValueError:
        print("Please enter a valid number")
