secret_number=9
guess_number=0
i=0
while (i<3):
    guess_number = int(input("Guess Number: "))
    i +=1
    if guess_number == secret_number:
        print("You WIN!")
        break
else:
        print("You failed!!!")
