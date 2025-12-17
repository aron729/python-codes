a=int(input('enter a number'))
b=a
result=0
while b>0:
    digit=b%10
    fact=1
    for i in range(1, digit+1):
        fact*=i
    result+=fact
    b//=10
if a==result:
    print('it is a krisnamurti number')
else:
    print('it is not a krishnamurti number')
