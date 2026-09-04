# 1. รับค่า text จากผู้ใช้
# 2. รับค่าจากอักขระที่ต้องการค้นหาจากผู้ใช้
# 3. แสดงผลจำนวฯอักขระในข้อความ text

# ตัวอย่างหน้าจอ
# Insert your text: Theerapat Tabsawat
# Character to find: O
# 5 letters 'O' found in 'Theerapat Tabsawat'



print("\n=== ITERATING THROUGH STRING ===")
count = 0 
text = input("Insert your text:")
char = input("Characte to find:")

for letter in text:
    if letter == char:
        count += 1
        print(f"{count} letters '{char}' found in '{text}'")
""""""



# เขียนโปรแกรมตรวจสอบความแข็งแรงของ PASSWORD
# นิยามของ storong password คือ ยาวมากกว่า 8 ตัว มีอักขระ @ 1 ตัว, มีตัวเลข, มีตัวอักษร

# ตัวอย่างหน้าจอ
# Insert your password: Theerapat
# Your password is not strong!

password = input("Insert your password:")
lenght = len(password)
words = password.split('@')

if len(words) > 1: password.count('@') == 1 
left = words[0].isalnum()
right = words[1].isalnum()

left = False;
right = False;

if lenght >= 8 and len(words) == 2 and left == True and right == True:
    print("Your password is strong!")
else:
    print("Your password is not strong!")