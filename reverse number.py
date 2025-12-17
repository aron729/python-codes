num=int(input('enter your number'))
r=0
while(num>0):
    digit=num%10
    r=r*10+digit
    num=num//10
print(r)
