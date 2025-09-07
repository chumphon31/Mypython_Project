# สร้างโปรแกรมเครื่องคำนวณของตัวเลข 2 จำนวนที่รับทางแป้นพิมพ์ ได้แก่ บวก ลบ คูณ หาร โดยทำเป็นเมนูให้ผู้ใช้เลือก ผู้ใช้เลือกเมนูไหนให้คำนวณตามเมนูอื่นๆ แล้วแสดงผล

# แสดงชื่อโปรแกรม
# รับค่าตัวเลข 2 จำนวน
# แสดงเมนูให้ผู้ใช้เลือก
# การคำนวณตามเมนูที่ผู้ใช้เลือก
# การแสดงผลลัพธ์ที่ได้จากการคำนวณ
# นำ Code  จาก Python32.py  เพิ่ม Function  เป็น 5  Function

def showHeader() :
    print('@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@')
    print('          เครื่องคิดเลข          ')
    print('@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@')


def showMenuAndSelect() :
    print('                               ')
    print('1. บวก (+)')
    print('2. ลบ (-)')
    print('3. คูณ (*)')
    print('4. หาร (ํ÷)')
    print('                               ')
    print('@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@')
    print('                               ')
    check_function = check_Function_Select()
    return check_function


def check_Function_Select() :
     menu = int(input('ป้อนเมนูที่ต้องการคำนวณ (1-4) : '))
     while menu < 1 or menu > 4 :
         print('คุณเลือกเมนูไม่ถูกต้อง')
         menu = int(input('ป้อนเมนูที่ต้องการคำนวณ : ')) 
     return menu


def calculator() :
    menu = showMenuAndSelect()
    num1 = float(input('ป้อนตัวเลขที่ 1 : '))
    num2 = float(input('ป้อนตัวเลขที่ 2 : '))
    print('                               ')
    print('@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@')
    
    
    if menu == 1 :
        result = num1+num2
    elif menu == 2 :
        result = num1-num2
    elif menu == 3 :
        result = num1*num2
    elif menu == 4 :
        result = num1/num2
    return result

    
def showResult() :
    result = calculator()
    print('                               ')
    print(f'ผลลัพธ์ที่ได้จากการคำนวณ คือ {result:,.2f}')
    print('                               ')
    print('@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@')





showHeader()
showResult()