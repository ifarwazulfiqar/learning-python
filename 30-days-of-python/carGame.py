#start="to start the car"
#stop="to stop the car"
#quit= "to exit"
car_started=False
car_stopped=True
while(True):
    user_input=input(">").lower()
    if user_input=="start":

        if(not car_started):
            print("Car started...Ready to go!")
            car_started = True
            car_stopped = False
        else:
            print("Car has already started.")

    elif user_input=="stop":
        if (not car_stopped):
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
        break
    else:
        print("I don't understand that...")