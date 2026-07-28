#Mini Program - FUN Car Game
car_started=False
car_stopped=True
print('''
                                       "FUN CAR GAME"''')
print()
name=input("Write your name:")
print("Hi,",name,",Welcome to this Car Game!")
print("I know, it is not with GUI, so you will use your imagination :)")
print("Type 'help' to start")
while True:
    user_input=input(">").lower()
    if user_input=="start":

        if not car_started:
            print("Car started...Ready to go!")
            car_started = True
            car_stopped = False
        else:
            print("Car has already started.")

    elif user_input=="stop":
        if not car_stopped:
            print("Car stopped.")
            car_started = False
            car_stopped = True
        else:
            print("Car has already stopped.")
    elif user_input == "help":
        print('''
 start - to start the car
 stop - to stop the car
 quit - to exit''')
    elif user_input=="quit":
        print("Hope you had a fun ride, run again to enjoy more! BYE:)")
        break
    else:
        print("I don't understand that... :(")