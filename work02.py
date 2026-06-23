# string Method
call_sing = "   Bravo   "
massage = "EMERGENCY RADIO"

#การจัดการ Mhite Space
clean_call_sing = call_sing.strip()
print(clean_call_sing)

# การเปลี่ยนตัวพิมพ์ใหญ่ - เล็ก
upp_call_sing = call_sing.upper()
print(upp_call_sing)
low_call_sing = call_sing.lower()
print(low_call_sing)

#ตรวจสอบข้อความ
if "EMERGENCY" in massage:
    print("มีข้อความ EMERGENCY อยู่ใน massage")
    