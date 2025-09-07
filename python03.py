#คำสัง เเสดงผล เเตกต่างกันใน Print() เดียว
# มีให้เลือก 4 วิธี 
# ใช้ , โดยทุกๆ  comma จะมีเว้นวรรค  1 ช่อง 1 Space
print('สวัสดี',555,'wow wow wow',True,999,'hi...')

#ใช้+ เเต่มีข้อเเม้ คือข้อมูลที่ไม่ใช้ String ต้องเเปลให้เป็น String 
# คำสั่งที่ใช้เเปลง String คือ Str(???)  เเล้วก็ไม่มีเว้นวรรคให้เหมือน ,
print('hello '+str(555) +' wow wow wow '+' ' +str(True)+' '+str(999) +' hi... ' +str(10+20))

# ใช้ Modthod Format() แต่มีข้อมูล คือ ข้อมูลใดที่ไม่ใช่ String ให้เอาไปใส่ไว้ในวงเล็บ ของ format()
# และตำแหน่งข้อมูลนั้นให้ใส่เป็น {}
print('hello {} wow wow wow {} {} hi... {}' .format(555,True,999,10+20))
print('test {2} year {1} '.format(20,50,5))

# ใช้ f- string ต้องมีตัว f  อยู่ข้างหน้า เเละ 

print(""""
      This is a comment
        written in 
        more than just one line
      """)

print('''
      This is a comment
        written in 
        more than just one line
    ''')

x,y,z = 'hello','wold','why'
print(x,y,z)