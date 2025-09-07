# Break  เเละ ออก  Continue ใน Loop
# Break ใน loop ทำงานเมื่อใด ให้หยุด การทำงานของ loop ทันที
#continue ใน loop ทำงานเมื่อใด ให้ข้ามการทำงานของ loop ในรอบนั้นไป  

# for a in range(10):
#     print(f'{a+1} Hello')
#     if a == 3:
#         continue  # หยุดการทำงานของ loop ทันทีเมื่อ a เท่ากับ 3
#     print(f' {a+1} Hello again')  # จะไม่ทำงานเมื่อ a เท่ากับ 3
#     print('------------------')
        
for b in range(10):
        print(f'{b+1} Hello')
        if b == 3:
            break # หยุดการทำงาน ทันทีเมื่อ a เท่ากับ 3
        print(f' {b} Hello again')  # จะไม่ทำงานเมื่อ a เท่ากับ 3
        
    