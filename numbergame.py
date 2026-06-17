import random
playing=True

number=str(random.randint(0,9))

print("I will generate a number from zero to nine, you will have to guess number one answer at a time." )
print("The game ends when you get one hero!")

while playing:

    guess=input("Give me your best guess! \n")
    if number==guess:
        print("You win the game!")
        print("Your number was", number)
        break

    else:

        print("Your number wasn't quite correct. Try again. \n")