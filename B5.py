import sys
try:
   examination_fee = 500000
   cost_fee = 0
   warning = ""
   name_patient = input("Nhập tên bệnh nhân: ")
   age_patient = int(input("Nhập tuổi của bệnh nhân: "))
   if age_patient < 0 or age_patient > 150:
       print("Tuổi phải ở trong mức hợp lý")
       sys.exit()
    
   concentration_SpO2 = float(input("Nhập nồng độ oxi (%): "))
   if concentration_SpO2 < 0 or concentration_SpO2 > 100:
       print("Nồng độ O2 trong máu phải từ 0 - 100!")
       sys.exit()
    
   rate_heart = int(input("Nhập nhịp tim của bệnh nhân: "))

   if rate_heart < 0:
       print("Nhịp tim không thể âm!")
       sys.exit()
   is_BHYT = input("Bệnh nhân có bảo hiểm y tế không (yes/no): ")
   if is_BHYT is not ["yes", "no"]:
       print("Gía trị BHYT không hợp lệ")
       sys.exit()
except ValueError:
    sys.exit()
if concentration_SpO2 < 90 or rate_heart > 120:
    warning = "Báo động đỏ (Cấp cứu khẩn)"
elif (concentration_SpO2 > 90 and concentration_SpO2 < 95) or (rate_heart >= 100 and rate_heart < 120):
    warning = "Báo động vàng (Theo dõi sát)"
else:
    warning = "Khám thường"

is_BHYT = True if is_BHYT == "yes" else False

if (age_patient < 6 or age_patient >= 80) and is_BHYT:
    cost_fee = 0
elif is_BHYT:
    cost_fee = examination_fee * 0.5
else:
    cost_fee = examination_fee

print("------ PHIẾU SÀNG LỌC BỆNH NHÂN ------")
print(f"{'Họ và tên':<18} : {name_patient.upper()}")
print(f"{'Tuổi':<18} : {age_patient} tuổi")
print(f"{'Bảo hiểm y tế (BHYT)':<18} : {'Có (Giảm trừ theo quy định)' if is_BHYT else 'Không'}")
print(f"{'Chỉ số SpO2':<18} : {concentration_SpO2}%")
print(f"{'Nhịp tim':<18} : {rate_heart} bpm")
print(f"{'Trạng thái':<18} : {warning}")
print(f"{'Chi phí khám':<18} : {cost_fee:,.0f} VND")


