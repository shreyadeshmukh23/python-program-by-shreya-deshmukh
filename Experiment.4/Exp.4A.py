n=int(input('enter number of element:'))
numbers=[]
for i in range(n):
    num=int(input('enter elment{i+1}:'))
    numbers.append(num)
total=sum(numbers)
average=total/n if n>0 else 0
print('list:',numbers)
print('sum of elements:',total)
print('average of element:',average)