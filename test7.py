# Test Function pattern 4
# Fanction |  have parameter and have return (More parameter)| + Input


def head_program():
       print('--------------------------------')               
       print('Program Calculate Area of circle')
       print('--------------------------------')
    

def radius_input():
       r = float(input('Enter radius of circle (m) : '))
       return r


def circle_area(r):
       return 3.14*r**2


def circum(r):
    return 2*3.14*r
    


head_program ()
r = radius_input()
print(f'Area of circle (m2): {circle_area(r):,.2f}')
print(f'Circumference of circle (m): {circum(r):,.2f}')

