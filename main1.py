units = int(input("please the units consumed"))

if (units < 50):
    amount = units*2
    surcharge = 25

elif (units < 100):
    amount = units*3
    surcharge = 35

elif (units < 200):
    amount = units*4
    surcharge = 45
else:
    amount = units*5
    surcharge = 50

total = amount + surcharge
print("electricity bill amount = ",total)