a=input('enter your charecter')
if((a>='0') and (a<='9')):
    print('it is a digit')
elif((a>='a') and (a<='z')) or ((a>='A') and (a<='Z')):
    print('it is a alphabet')
else:
    print('you enter other then alphabet & digit')
