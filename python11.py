#สร้าง โปรเเกรม ผลรวมคะแนน โดย ป้อน รหัสนักศึกษา  , ชื่อ นักศึกษา , คะเเนนสอบ กลางภาค , ปลายภาค คะเเนนเก็บ ผ่านทางการป้อนข้อมูล
# เเละเเสดงผล ข้อมูลที่ป้อนคะเเนน รวม

print('+++++++++++++++++++++++++++++')
print('Student Score Program')
Stdcode = input('Input Student Id: ')
Stdname = input('Input Student mame: ')
midscore  = input('Input Mid Score: ')
finalscore  = input('Input final Score: ')
quizscore  = input('Input Quiz Score: ')
sumscore = float(midscore) + float(finalscore) + float(quizscore)

print(f'Name: {Stdname} Student ID: {Stdcode}')
print(f'Mid Score: {midscore} Final Score: {finalscore} Quiz Score: {quizscore}')
print(f'Total Score {((sumscore)):.2f}')

print('++++++++++++++++++++++++++++++++')
print('Total Score Calculation Program')
print('Display with comma')
print('++++++++++++++++++++++++++++++++')
print('Name:',Stdname, 'Student ID:',Stdcode ) # ,
print('Mid Score:',midscore,'|','Final Score:',finalscore,'|','Quiz Score:',quizscore)
print('_______________________________')
print('Total Score:',sumscore)
print('_______________________________')
if sumscore >= 70 :
    print('Pass')
    print('Student passed the exam.')
else:
    print('Did not pass')
    print('Student did not the exam.')





print() # + 
print() # .format(stdname,stdcode)