a=(input('enter your word'))
r=''
for char in a:
    r=char+r
if a==r:
    print(a,"is palindom")
else:
    print(a ,"is not palindom")
