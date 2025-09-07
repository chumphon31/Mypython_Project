# สร้างโปรเเกรม คำนวนพื้นที่ห้องสี่เหลี่ยม สำหรับทาสี 
# โดย ทาสี ผนังทั้ง 4 ด้าน เเละ เพดานห้อง 
# โดย สี 1 เเกลรอน ทาได้ 5 ตรม.  / 1 เเกลรอน ราคา 500 บาท
# โดย พื้นที่ 5 ตรม. ใช้เวลา 1 ชั่วโมง / ใช้คนงาน 1 คน  
# พนังงาน 1 คน ทำงาน ได้ 8 ชั่วโมง / คนงาน 1 คน ค่าจ้าง 400 บาท / วัน

# จงสร้างโปรเเกรม ให้เเสดงผล ดังนี้
# 1. รับค่าความกว้าง ความยาว ความสูง ของห้อง , จำนวนวันที่ กำหนดส่งงาน
# 2. คำนวณหาพื้นที่ผนังทั้ง 4 ด้าน เเละ เพดาน เเละ (เเสดงผล พื้นที่ทั้งหมด )
# 3. คำนวณหาจำนวนเเกลลอนสีที่ต้องใช้ (เเสดงผล จำนวนเเกลลอนสีที่ต้องใช้)
# 4. คำนวณหาค่าใช้จ่ายในการซื้อสี (เเสดงผล ค่าใช้จ่ายในการซื้อสี หน่วยเป็นบาท) 
# 5  คำนวนหาเวลาในการทาสี (เเสดงผล เวลาในการทาสี หน่วยเป็น วัน) 1 วัน = 8 ชั่วโมงทำงาน / งานต้องเสร็จภายใน 1 วัน
# 6. คำนวนหาค่าแรงงาน (เเสดงผล ค่าแรงงาน หน่วยเป็นบาท) 
# 7. คำนวณหาค่าใช้จ่ายทั้งหมด (เเสดงผล ค่าใช้จ่ายทั้งหมด หน่วยเป็นบาท)

# ตัวอย่างผลลัพธ์
# *********************************************
# ***** Painting room Calculation Program *****
# *********************************************

# Enter Room Widths Value : 5 M.
# Enter Room Leght Value : 7 M.
# Enter Room high Value : 4 M.
# Enter Death line : XX  Day.

# *********************************************
# Total area = xx Sqm.
# Use Color = xx  Galron.

# *********************************************
# Work Time = xx Day.
# Total Use Employee = xx Person.

# *********************************************
# Employee Cost = xx Baht.
# Color Cost = xx Baht.

# *********************************************
# Total Cost = xx Baht. 

# *********************************************

# 1 วัน = 1 | 1 วัน ครึ่ง  = 1.5 

def banner():
       print("*********************************************")
       print("***** Painting room Calculation Program *****")
       print("*********************************************")
       
       
       
def break_page():
        print('                                             ')
        print("*********************************************")
       
              
       
def input_data():
       w = float(input('Enter Room Widths Value (M) : '))
       print(f'\033[1A\033[2KEnter Room Widths Value (M) : {w:.2f} M.')
       l = float(input('Enter Room Leght Value (M) : '))
       print(f'\033[1A\033[2KEnter Room Leght Value (M) : {l:.2f} M.')
       h = float(input('Enter Room high Value : '))
       print(f'\033[1A\033[2KEnter Room high Value (M): {h:.2f} M.')
       d = float(input('Enter Death line : (Day) : '))
       print(f'\033[1A\033[2KEnter Death line : {d:.1f} Day.')
      
       # สมการหาพื้นที่ | ยาว * กว้าง + ((ยาว * สูง) + (กว้าง * สูง) * 2)
       area = l*w + ((l*h)*2)+((w*h)*2) 
       #สมาการหาจํานวนเเกลลอนสี พื้นที่ / 5 |   -> 5 คือ 5 ตรม. สี 1 เเกลอน ทาได้ 5 ตรม.
       color_use = area/5
       #สมาการหา เวลาในการทาสี   5 ตรม. ใช้เวลา 1 ชม. | 8 ชม. = 1 วัน
       work_time = (area/5)/8
       #สมาการหาจำนวนคน  จำนวนวันที่ต้องใช้ทาสี / 8  |  8 คือ 1 วัน - คนงาน 
       employee_use = work_time/d
       
       return w, l, h, d, area, color_use, work_time,employee_use



def cost_culculate():
       widht,lenght,high,death_line,area,color_use,work_time,employee_use = input_data()
       
       #สมาการหาค่าเเรง ของคนงาน จำนวนคน * ค่าเเรงต่อวัน 
       emplyee_cost = employee_use*400*death_line
       #สมาการหา ค่าสี  จำนวนสีที่ใช้ * ค่าสีต่อเเกลอน
       color_cost = color_use*500
       #สมาการหา ค่าใช้จ่ายทั้งหมด 
       total_cost = emplyee_cost + color_cost
       
       return area,color_use,work_time,employee_use,emplyee_cost,color_cost,total_cost





def show_display():
       area,color_use,work_time,employee_use,emplyee_cost,color_cost,total_cost = cost_culculate()
       break_page()
       print(f'Total area = {area:,.2f} Sqm.')
       print(f'Use color = {color_use:,.2f} Galron.')
       break_page()
       print(f'work Time = {work_time:,.1f} Day.( Working with 1 Employee ) ')
       print(f'Use Employee = {employee_use:,.1f} Person. ( finish in Death Line ) ')
       break_page()
       print(f'Employee Cost = {emplyee_cost:,.2f} Baht')
       print(f'Color Cost = {color_cost:,.2f} Baht')
       break_page()
       print(f'Total Cost = {total_cost:,.2f} Baht.')
       break_page()




banner()
show_display()
