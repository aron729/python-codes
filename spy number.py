a=int(input('enter your number'))
b=a
sum=0
product=1
while b>0:
    digit=b%10
    sum+=digit
    product*=digit
    b//=10
if sum==product:
    print("It is a spy number ")
else:
    print("It is not a spy number")

