while True :
    try:
        days_left = int(input("How many days until the workshop? "))
        break
    except ValueError:
        print("Please enter a valid number!")

coffee = 0; 

for i in range(days_left):
    while True:
        try:
            coffee += int(input("Day " + str(i+1) + " - How many cups of coffee did you drink? "))
            break
        except ValueError:
            print("Please enter a valid number!")

print("Total coffee before the workshop: " + str(coffee) + " cups")
print("Steady fuel for the big day! ☕")
