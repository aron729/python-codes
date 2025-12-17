a=int(input('entrr your number'))
b=str(a)
c=len(b)
d=sum(int(digit)**c for digit in b)
if a==d:
    print('it is a armstrong number')
else:
    print('it is not a armstrong number')
