a=int(input('enter your number'))
b=str(a)
num_digit=len(b)
sum_of_powers=sum(int(digit)**num_digit for digit in b)
if a ==sum_of_powers:
    print('It is armstrong number')
else:
    print('It is not a armstrong number')
