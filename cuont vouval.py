a=(input('enter your word'))
count=0
for char in a:
    if char in'aeiouAEIOU':
         count+=1
print('Number of vouval',count)
