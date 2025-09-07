# คำสั้ง if else
#.upper() คือ Modthode สำหรับ ทำให้ String  เป็นตัวใหญ่ | .lower() สำหรับ ทำให้ String  เป็นตัวเล็ก 
sub_u = input('ป้อนชื่อย่อ ม เอเชีย: ')
if sub_u.upper() == 'SAU' :
    print('Correct')
else :
    print("""Incoreect
Please Use Uppercase letters""")