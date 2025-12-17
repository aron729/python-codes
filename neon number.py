a=int(input('enter your number'))
s= a**2
result=0
while s>0:
    result+=s%10
    s//=10
if a ==result:
    print('it is a neon number')
else:
    print('it is not a neon number')
