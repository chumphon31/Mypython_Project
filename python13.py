# การแปลงข้อมูล ใดๆ เป็น String (str)
# Fundamental
# แปลงข้อมูล STR เป็น -> number ใช้ (Int) จำนวนเต็ม | -> ใช้ Float  ถ้าเป็นทศนิยม | 
# Print -> แสดงผลข้อมูล 
# Iuput -> รับข้อมูล ที่เป็น str  เท่านั้น 
# **********************************************
# สร้างโปรเเกรม คำนวนเงินเดือน สุทธิ หลังจ่าย 
# หักภาษี 7% , หักประกันสังคม 3% ของเงินเดือน
# โดยรับค่า ชื่อ พนักงาน , รหัสพนักงาน , เงินเดือน  เเสดงผล ที่รับมา 
# พร้อมกับ รายละเอียด ค่าภาษี , ค่าประกันสังคม , เเละ ต้องจ่าย เงินเดือนสุทธิเท่าไหร ่



print('Payroll Calculation Program')
print('+++++++++++++++++++++++++++')
print('                           ')
name = input('Please Fill Employee name: ')
id = input('please Fill Employee ID: ')
salary = float(input('Please Fill Salary Employee: '))
vat_ex = float(salary*0.07)
ss_ex = float(salary*0.03)
total = float((salary-vat_ex)-ss_ex)
# print('---------------------------')
# print('Payroll Display Program')
# print('---------------------------')
# print('                           ')
# print(f'| Employee Name: {name} |')
# print(f'| Employee ID: {id} |')
# print(f'| Tax deducted (7%): {vat_ex:,.2f} Baht ' )
# print(f'| Social security deduction (3%): {ss_ex:,.2f} Baht |')
# print('                           ')
# print('---------------------------')
# print(f'Totol Salary: {total:,.2f} Baht')
# print('---------------------------')

# print('---------------------------')
# print('Payroll Display Program')
# print('---------------------------')
# print('                           ')
# print('| Employee Name:',name,'|','Employee ID:',id,'|')
# print('Tax deducted (7%):',vat_ex,'Bath')
# print('Social security deduction (3%):',ss_ex,'Bath')
# print('---------------------------')
# print('Total Salary:',total,'Bath')
# print('---------------------------')

print('---------------------------')
print('Payroll Display Program')
print('---------------------------')
print('                           ')
print('| Employee Name: {} | Employee ID: {} |' .format(name,id))
print('Tax deducted (7%): {1:,.2f} Bath | Social security deduction (3%): {0:,.2f} Bath'.format(ss_ex,vat_ex))
print('Social security deduction (3%): {:,.2f} Bath'.format(ss_ex))
print('---------------------------')
print('Total Salary: {:,.2f} Baht'.format(total))
print('---------------------------')