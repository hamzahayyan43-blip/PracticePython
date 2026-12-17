secret_number = 18
while True:
    guess = int(input("GUESS A NUMBER     "))
    if guess == secret_number:
         print("Correct number")
         break
    else:
        print("Wrong number")
    print()