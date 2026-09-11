#calculate_electricity_cost(units)

def calculate_electricity_cost(units):
    if units <= 50:
       cost = units * 2.50
    elif units <= 100:
       cost = 50 * 2.50 + (units - 50) * 3.00
    elif units <= 200:
       cost = 50 * 2.50 + 50 * 3.00 + (units - 100) * 3.50
    else:
       cost = 50 * 2.50 + 50 * 3.00 + 100 * 3.50 + (units - 200) * 4.00
    return cost + 25

while True:
    print("===== โปรแกรมคำนวฯค่าไฟฟ้า =====")
    print("1.คำนวณค่าไฟ")
    print("2.ออกจากโปรแกรม")
    choice = input("เลือกเมนู: ")
    if choice == "1":
       print()
       units = float(input("กรอกจำนวนหน่วยไฟฟ้า: "))
       print()
       if units < 0:
           print("จำนวนหน่วยต้องไม่ติดลบ")
       else:
        print("1-50 หน่วย: 125.00 บาท")
        print("51-100 หน่วย: 150.00 บาท")
        print(f"101-{units} หน่วย: {(units - 100) * 3.50 } บาท")
        print("ค่าบริการ: 25.00 บาท")
        print()
        print(f"รวมค่าไฟทั้งสิ้น: {calculate_electricity_cost(units):.2f} บาท")
    elif choice == "2":
       break
    else:
       print("เลือกเมนูไม่ถูกต้อง")



