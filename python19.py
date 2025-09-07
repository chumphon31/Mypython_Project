# ทำโปรเเกรมให้ป้อนข้อมูล สายรถเมย์ โดยให้ป้อนสายรถเมย์ เเละเเสดงผลว่าไปไหน
# 84 -> ไปอ้อมน้อย วัดไร่ขิง
# 81 -> ไป พรานนก ศิริราช
# 80 -> ไป สนามหลวง บางขุนนนท์ ปิ่นเกล้า 
# 8 -> ไป สะพานพุทธ เดอะมอล์ บางกระปิ
# 7 -> ไปคลองเตย พระประเเดง 
# สายอื่นๆ ให้เเสดง ข้อความ ยังไม่มีข้อมูล


print('Check Bus Number Program')
print('-----------------------')
bus_num = input('Please Fill Bus Number: ')

if bus_num == "84" :
    print('go to Omnoi Wat Rai Khing')
elif bus_num == "81" :
    print('go to Phran Nok Siriraj')
elif bus_num == "80":
    print('go to Sanam Luang Bang Khun Non Pin Klao')
elif bus_num == "8" :
    print('go to Saphan Phut The Mall Bang Kapi')
elif bus_num == "7":
    print('go to Klong Toey Phra Pradaengwx')
else :
    print('Not found data')
