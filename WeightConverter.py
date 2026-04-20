
#My logic code

weight=input('Weight: ')
unit=input('L(bs) or K(g): ')

if unit=='L 'or unit=='l':
    weight1=int(weight)*0.45
    print('You are ',weight1,'kgz')
else:
    unit=='K 'or unit=='k'
    weight2=int(weight)*2.2
    print('You are ',weight2,'pounds')


#COde from mosh

weight=int(input('Weight: '))
unit=input('L(bs) or K(g): ')

if unit.upper()=='L ':
    converted=weight*0.45
    print(f"you are {converted} kilos")

else:
    converted=weight/0.45
    print(f"you are {converted} pounds")
