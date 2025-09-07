# ทำโปรเเกรม คิดค่า คอมมืชชั่น สำหรับ พนักงานขาย 
# ป้อนชื่อ พนักงาน  เเละ ยอดขาย (ทางเเป้นพิมพ์)
# เเสดง ข้อมูล คอมมิชชั่น ทางหน้าจอ 
# ค่าคอมมิชชั่น ยอดขาย ไม่เกิน 100k  (10%) จากยอดขาย
# ค่าคอมมิชชั่น ยอดขาย เกิน 100k  (15%) จากยอดขาย


print('Comisson Calculation Program')
print('----------------------------')

name = input('Fill Sale name: ')
sales = float(input('fill Sales Value: '))

print('----------------------------')
print('Comisson Display Program')
print('----------------------------')
if sales <= 100000 :
    commisson= f'{(sales*0.1):,.2f}'
else:
    commisson = f'{(sales*0.15):,.2f}'

print(f'Name Employee: {name} ')
print(f'Sales Value: {sales} Baht')
print('----------------------------')
print(f'You earn commission: {commisson} Bath')
print('----------------------------')