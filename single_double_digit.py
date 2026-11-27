n=int(input("enter a num:"))

if n>=0 and n<=9:
    print("single digit")

elif n>=10 and n<=99:
    print("double digit")

else:
    print("either three digit or neg number")