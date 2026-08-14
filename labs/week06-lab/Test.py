#เขียน FUNCTION แปลงหน่วยสกุลเงิน ที่สามารถแปลงเงินจาก
"""
THB <-> USD .. 1 USD = 32 THB
THB <-> JPY .. 100 JYP = 22 THB

โดยใช้ชื่อและการใช้งาน
function convert_currency(100, "USD")

แสดงผลออกทางหน้าจอ
100 THB = 3.3 USD

และทดสอบการใช้งาน fuction ที่ตัวเองเขียนด้วย

"""

def convert_currency(a, b):
    if b == "USD":
        print(f"{a} THB = {a / 32.0} USD")
    elif b == "THB":
        print(f"{a} USD = {a * 32.0} THB")
    elif b == "JPY":
        print(f"{a} THB = {a / 0.22} JPY")
    elif b == "THB_JPY":
        print(f"{a} JPY = {a * 0.22} THB")

convert_currency(100, "USD")
convert_currency(100, "THB")
convert_currency(100, "JPY")
convert_currency(100, "THB_JPY")

""""""""

def convert_currency(a, b):
    if b == "USD":
        print(f"{a} THB = {a / 32.0} USD")
    else:
        print(a, "USD =", a * 32.0, "THB")

convert_currency(100, "USD")
convert_currency(100, "THB")