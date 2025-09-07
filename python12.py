# สร้างโปรเเกรม คำนวน สีที่ต้องใช้ กี่ เเกลรอล ในการทาสี ผนัง ห้อง เเละ เพดาน ของห้อง 4 เหลี่ยม โดยให้ รับ ความยาว * ความกว้าง * ความสูง (เมตร)
# โดยสี 1 เเกลลอน  = 1.25 ตารางเมตร 
# เเสดงผล พื้นที่ที่ต้องทา เเละ จำนวนเเกลรอนที่ คำนวนได้ 

print('++++++++++++++++++++++++++++++++++++++++++')
print('Color Calculation Program')
print('++++++++++++++++++++++++++++++++++++++++++')

widths =   float(input('Input Room Widths Value: '))
leght = float(input('Input Room Leght Value:'))
high = float(input('Input Room high Value: '))
sumarea = (leght*widths)+((leght*high)*2)+((widths*high)*2)
usecolor = float(sumarea)/ float(1.25)

print(f'ํYou Area = {sumarea} Sqmm. Use Color = {usecolor} Galron')