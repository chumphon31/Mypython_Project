# Test Function pattern 4
# Fanction |  have parameter and have return (More parameter)| + Input + If - else


def head_program():
       print('*********************************')               
       print(' Culculator Program ( + - * ÷ )'  )
       print('*********************************')                            
                    
    
def slc_func():
       print('1. Plus   (+)')
       print('2. Minus  (-)')
       print('3. Multi  (*)')
       print('4. divide (÷)')   
       print('---------------------------------')                            
       menu = int(input('Enter your menu (1-4) : '))
       return menu

def calculator():
       menu = slc_func()
       no1 = float(input('Enter number 1 : '))
       no2 = float(input('Enter number 2 : '))
       print('---------------------------------')
       if menu == 1:
              print(f'You Value : {no1} + {no2} = {no1 + no2}')
       elif menu == 2:
              print(f'You Value : {no1} - {no2} = {no1 - no2}')
       elif menu == 3:
              print(f'You Value : {no1} * {no2} = {no1 * no2}')
       elif menu == 4:
              print(f'You Value : {no1} / {no2} = {no1 / no2}')
       else:
              print('You select menu is not correct')
       print('---------------------------------')





head_program()
calculator()

