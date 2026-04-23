num=int(input("Enter your number-> "))
if num >1:
    for denominator in range(2,num):
        if(num%denominator==0):
            print("Its not prime")
            break
    else:
        print("ITs PRIMEEE")
else:
    print("NOT PRIME")