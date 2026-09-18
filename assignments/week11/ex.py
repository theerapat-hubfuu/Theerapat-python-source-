try:
    num1 = float(input("ตัวเลขที่ 1: "))
    num2 = float(input("ตัวเลขที่ 2: "))
    operator = input("เครื่องหมาย(+,-,*,/)")
    
    result = 0
    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        result = num1 / num2
    else:
        raise ValueError("เครื่องหมายต้องเป็น + - * / เท่านั้น")
    
    print(f"{num1} {operator} {num2} = {result}")
    
except ValueError:
    print("ทำดีๆเขาให้เขียนเลข")
    
except ZeroDivisionError:
    print("เจ๋งครับแต่เขาไม่ได้ให้ใส่ 0")

except Exception: 
    print("ทำไรอะไม่ได้ผมก็ไม่รู้")

else:
    print("คำนวณข้อมูลเรียบร้อยแล้ว")
    
finally:
    print("ไปทำมาใหม่")
    