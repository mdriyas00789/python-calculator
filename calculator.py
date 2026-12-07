print('Simple Calculator')
print('1.ADD')
print('2.SUB')
print('3.MULTIPLE')
print('4.DIVIDE')
choice=input("enter a choice1,2,3,4")
num1=float(input("enter no1:"))
num2=float(input("enter no2:"))
if choice=="1":
  print('result:',num1+num2)
elif choice=="2":
  print('result:',num1-num2)
elif choice=='3':
  print('result:',num1*num2)
elif choice=='4':
  if num2==0:
    print('cant divided by 0')
  else:
    print('result:',num1/num2)
else:
  print('entered wrong choice')
