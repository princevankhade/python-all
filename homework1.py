speed = int(input("Enter the speed of the car: "))
if speed <= 60:
    print("Free to go.")
elif speed <= 80:
    print("20$ fine.")
else:
    print("150$ fine.")