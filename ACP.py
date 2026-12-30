print("=============================================")
print("       WELCOME TO HOLIDAY PLANNER!"         )
print(" Where your needs for a holiday are met!")
print("           Time to use it!"                )
print("=============================================")
print()

print("Pick Your Holiday Type:")
print("Enter 1 for a Relaxed holiday-Perfect in this weather!")
print("Enter 2 for a Adventurous holiday-Great fun in the holidays!")
print()

holiday_type=int(input("Please enter your choice: "))
print()


if holiday_type == 1:
    print("YOUR TYPE OF HOLIDAY IS: A RELAXED HOLIDAY")
    print("Time to decide what type of a relaxed holiday!")
    print()
    print("Pick what type of a relaxed holiday:")
    print("Enter 1 for a 3 day Face Spa and Face Massage at a resort. ")
    print("Enter 2 for a 3 day Body Spa and Body Massage at a resort. ")
    print()
    relaxed_type=int(input("Please enter your choice: "))
    print()
    if relaxed_type==1:
        print("Your chosen activity: 3 day  Face Spa and Face Massage at a resort")
        print("A unique choice for full relaxation and lazy work")
        print("The best time for it is: In the Morning")
        print()
        extra_r=input("Enter Yes for extra info- not required but helpful, No if you don't need it :  ")
        if extra_r == "Yes":
            print("Remember: To bring Toiletries and Self care items along with clothes(general)")
        else:
            print("No problem :)")

    elif relaxed_type== 2:
        print("Your chosen activity: 3 day Body Spa and Body Massage at a resort")
        print("Best thing to releive stress")
        print("The best time for it is: In the Afternoon/Night")
        print()
        extra_r=input("Enter Yes for extra info- not required but helpful, No if you don't need it:  ")
        if extra_r == "Yes":
            print("Since it's a full body massage, bring: ( Underwear, Inners basically), (Shorts/Skirts), (Tank tops, Crop tops, Shirts) ")
            print("Anything that shows your skin- this is if your shy infront of the masseuse")
            print("This is better for couples too")
        else:
            print("No problem :)")

    else:
        print("Sorry it seems like you have not chosen 1 or 2")
        print("Try again!")


elif holiday_type == 2:
    print("YOUR TYPE OF HOLIDAY IS: A ADVENTUROUS HOLIDAY!")
    print("Time to decide what type of a adventurous holiday")
    print()
    print("Pick what type of a adventurous holiday:")
    print("Enter 1 for a Fun Day at the Theme park")
    print("Enter 2 for a Good Day at the Waterpark")
    print()
    adventure_type= int(input("Please enter your choice:"))
    print()
    if adventure_type == 1:
        print("Your chosen activity: Fun Day at the Theme Park")
        print("Super fun if there are tons of rides")
        print("The best time for it is: Morning")
        print()
        extra_a = input("Enter Yes for extra info- not required but helpful, No if you don't need it:  ")
        if extra_a == "Yes":
            print("Make sure to bring a Water-Bottle, Phone and Cash for snacks ")
            print("Don't wear full sleeves as it will be hot, bring a cap")
            print("Go with a friend for more fun!")
        else:
            print("No problem :)")

    elif adventure_type == 2:
        print("Your chosen activity: Good day at the Waterpark")
        print("So good if your of height")
        print("The best time for it is: Morning")
        print()
        extra_a = input("Enter yes for extra info- not required but helpful, No if you don't need it:  ")
        if extra_a == "Yes":
            print("Make sure to bring extra clothes such as- inners(You know what), Shirt/Dress and anything you would like")
            print("Bring a water bottle for hydration as you will be in the sun")
            print("Wear sleeveless like a bikini or only boxers if you want to tan if not wear anything that's allowed")

        else:
            print("No problem :)")

else:
    print("Sorry you haven't enteres the correct option")
    print("Choose again!")
    print()

print()
print("========================================")
print("     Your holiday plan is ready!")
print("         Enjoy your trip!")
print(       "Thanks for trying this!")
print("       Try again next time!")
print("========================================")
print()