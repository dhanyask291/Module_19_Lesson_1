print("========================================")
print("Welcome to CUSTOM RIDE BUILDER!")
print("Print where your need for a ride are met!")
print("========================================")
print()


vehicle_type=int(input("Please enter what type of vehicle you need: 1 for a Car and 2 for a Bike. :"))

if vehicle_type== 1:
    print("YOUR CHOSEN VEHICLE TYPE IS A CAR")
    print("Time to choose what type!")
    car_type=int(input("Please enter the number of your choice: 1 for a Mercedes Benz or 2 for a BMW a.k.a BMV :"))
    if car_type== 1:
        print("Your chosen brand is a Mercedes benz")
        print("A classic choice for classy entries")
        print("Speed: 251 mph")
        print("Interior: Burgundy")
        print("Exterior: Black")
        print("Special Feature: It is easy with navigation")

    else:
        print("Your chosen brand is a BMW/BMV")
        print("A must choice to give a formal statement and feel luxurious")
        print("Speed: 191 mph")
        print("Interior: Brown")
        print("Exterior: Black")
        print("Special Feature: Increased safety- No problems")

elif vehicle_type== 2:
    print("YOUR CHOSEN VEHICLE TYPE IS A BIKE")
    print("Time to choose what type!")
    bike_type=int(input("Please enter the number of your choice: 1 for a Yamaha Bike or 2 for a Honda bike :"))
    if bike_type==1:
        print("Your chosen brand is a Yamaha")
        print("Classic bike any rider would choose")
        print("Speed: 165 mph")
        print("Interior: M shaped seat/ design")
        print("Exterior: Shiny Black")
        print("Special Feature: Exclusive styling and Comfort")
    else:
        print("Your chosen brand is a Honda")
        print("Type of Gangsta vibe that makes you look cool")
        print("Speed: 215 mph")
        print("Interior: Black seat filled with comfort")
        print("Exterior: Colour of your choice, preferabbly:Red to make a bold statement")
        print("Special Feature: Easy revving but not too loud")

else:
    print("Sorry but it looks like you didn't press something from the options!")
    print("Please press 1 or 2")
    print("Thanks!")


print()
print("=========================================")
print("End of the customization!")
print("Thank you for trying it!")
print("Try again next time!")
print("=========================================")
