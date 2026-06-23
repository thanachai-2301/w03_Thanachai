# เรียงลำดับ
score = [10, 20, 30, 40, 50] #ต้นฉบับ
score_copy = score.copy()
# เรียงค่าจากน้อยไปมาก
score_copy.sort()
print(score_copy)
score_copy.sort(reverse=True)
print(score_copy)

if 50 in score:
    position = score.index(50)
    print(f"มี 50 อยู่ใน list และตำแหน่งของ 50 คือ {position}")
else:
    print("ไม่มี 50 อยู่ใน list")

