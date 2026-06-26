print ("select your ride:")
print ("1. bike")
print ("2. car")

choice = int(input("enter your choice"))

if( choice == 1):
    print("what type of bike")
    print("1.kawaski ninja h2r")
    print("2.ducati")

    choice2 = int(input("enter your choice2"))
    if(choice2 == 1):
        print("you have selected kawaski ninja h2r")
    else:
        print("you have selected ducati")

elif( choice == 2):
    print("what type of car")
    print("1.knc agera rs3")
    print("2.buggati chiron")

    choice3 = int(input("enter your choice2"))
    if(choice3 == 1):
        print("you have selected knc agera rs3")
    else:
        print("you have selected buggati")

else:
    print("wrong input")