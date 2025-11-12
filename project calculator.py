choice= int(input("1.Add\n 2.Subtract\n 3.Divide\n 4.Multiply"))
a=int(input("Enter a number value:"))
b=int(input("Enter a number value:"))
if choice==1:
    print(a+b)
elif choice==2:
    print(a-b)
elif choice==3:
    print(a/b)
elif choice==4:
    print(a*b)
else:
    print("You entered wrong input")




