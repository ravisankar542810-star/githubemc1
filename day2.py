a=58
print("welcome to game ")
for i in range(0,5):
    b=int(input("enter num"))
    if b < 1 or b > 100:
        print("invalid number")
    elif b>a:
        print("hint you num is higher")
    elif b<a:
        print("hint you num is smaller ")        
    else:
        print("congraluation you find correct number")