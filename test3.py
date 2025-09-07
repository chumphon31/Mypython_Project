# Test Function pattern 2 
#  Fanction have | parameter and no return |

def con_Amp(r3,v,a,pf,eff):
    print(f'Result value = {(r3*v*a*pf*eff)/1000:.2f} kW')
    

print('-----------------------------')
print(f'Your power consumption is: ')
con_Amp(1.732,400,1250,0.9,0.95) # Data in () = Argument
print('-----------------------------')
   