a=int(input('enter lower limit'))
b=int(input('enter upper limit'))
for i in range (a,b+1):
    if i%3==0:
        continue
    else:
        print(i)
