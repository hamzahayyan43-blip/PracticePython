for i in range(1,4):
    dayss = int(input("Enter the day ?"))
    temp = int(input("Enter the tempreture ?"))
    for j in range(1,5):
        dayss = int(input("Enter the day ?"))
        print(dayss,end="")
print()




for i in range(1, 4): #correct
    print("City", i)
    for j in range(1, 5): #correct
        temperature = float(input("Enter temperature for Day " + str(j) + ": "))
        print("Day", j, "Temperature:", temperature)
        print()
