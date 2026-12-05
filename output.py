hi = int(input("enter a number here: "))

if hi % 20 == 0:
    print("twist")

elif hi % 15 == 0:
    pass

elif hi % 5 == 0:
    print("fizz")

elif hi % 3 == 0:
    print("buzz")

else:
    print(hi)