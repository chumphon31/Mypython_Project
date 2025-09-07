# โปรแกรมคำนวณอายุ ค่า BMI และแปรผลค่า BMI ที่คำนวณได้ โดยมีการทำงานของโปรแกรมดังนี้
# ป้อนชื่อ พ.ศ. เกิด น้ำหนักหน่วยเป็นกิโลกรัม และส่วนสูงเป็นเซนติเมตร
# คำนวณอายุจาก พ.ศ. เกิดโดยเปรียบเทียบกับ พ.ศ. ปัจจุบัน และแสดงผล
# คำนวณค่า BMI จากน้ำหนักและส่วนสูงจากสูตร BMI = น้ำหนัก (กิโลกรัม) / ส่วนสูง (เมตร)^2 และแสดงผล กำหนดให้แสดงจำนวนทศนิยม 2 ตำแหน่ง
# แปลผลจากค่า BMI และแสดงผล โดย
# ค่า BMI น้อยกว่า 18.5 ให้แสดงผล น้ำหนักน้อยไป
# ค่า BMI ตั้งแต่ 18.5 ถึง 22.99 ให้แสดงผล น้ำหนักปกติ
# ค่า BMI ตั้งแต่ 23 ถึง 24.99 ให้แสดงผล น้ำหนักเกิน (ท้วม)
# ค่า BMI ตั้งแต่ 25 ถึง 29.99 ให้แสดงผล น้ำหนักเกิน (อ้วนระยะเริ่มต้น)
# ค่า BMI ตั้งแต่ 30 ถึง 39.99 ให้แสดงผล น้ำหนักเกิน (อ้วนมาก)
# ค่า BMI ตั้งแต่ 40 ขึ้นไป ให้แสดงผล น้ำหนักเกิน (อ้วนระดับรุนแรงมาก)


def head_program():
       print('***********************************************')             
       print('****              BMI Program              ****')
       print('***********************************************')
                            
                     
    
def input_data():
       n = input('ป้อนชื่อ : ')  
       by = input_birth_year()
       w = float(input('ป้อนน้ำหนัก :'))
       print(f'\033[1A\033[2Kป้อนน้ำหนัก : {w:.1f} กิโลกรัม')
       h = float(input('ป้อนส่วนสูง : '))
       print(f'\033[1A\033[2Kป้อนส่วนสูง : {h:.1f} เซนติเมตร')
       bmi = w/ (h/100)**2
       return n, by, w, h,bmi


def current_year():
       import datetime
       year_be = datetime.datetime.now().year+543
       return year_be

def input_birth_year():
       while True:
               birth_year = int(input('ป้อนปี พ.ศ. เกิด : '))
               if birth_year < current_year() -120 or birth_year > current_year():
                      print('กรุณาป้อน พ.ศ. เกิดใหม่อีกครั้ง')
                      continue
               else: 
                      return birth_year
              


def bmi_calculate ():
       n,by,w,h,bmi = input_data()
       if bmi < 18.5:  
              result = 'น้ำหนักน้อยไป' 
       elif bmi >=18.5 and bmi <=22.99:
              result = 'น้ำหนักปกติ'
       elif bmi >=23 and bmi <=24.99:
              result = 'น้ำหนักเกิน (ท้วม)'
       elif bmi >=25 and bmi <=29.99:
              result = 'น้ำหนักเกิน (อ้วนระยะเริ่มต้น)'
       elif bmi >=30 and bmi <=39.99:
              result = 'น้ำหนักเกิน (อ้วนมาก)'
       else:
              result = 'น้ำหนักเกิน (อ้วนระดับรุนแรงมาก)'
       return n,by,w,h,bmi,result
       

def show_display():
       name,birth_year,weight,height,bmi_cal,bmi_result = bmi_calculate()
       print('***********************************************')
       print(f'คุณ{name} เกิดปี พ.ศ. {birth_year} อายุ {current_year() - birth_year} ปี')
       print(f'น้ำหนัก {weight} กิโลกรัม ส่วนสูง {height} เซนติเมตร')
       print(f'ค่า  BMI ที่คำนวณได้ คือ {bmi_cal:,.2f}')
       print(f'แปลงค่าค่า BMI ที่คำนวนได้ คือ {bmi_result}')   
       print('***********************************************')
       



head_program() 
show_display()