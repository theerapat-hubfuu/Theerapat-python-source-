print("1. Convert THB to USD")
print("2. Convert USD to THB")
choice = input("Choose option: ")


if choice == "1":
    THB = float(input("Amount: "))
    THB_USD = THB / 35.5
    print("Convert to", THB_USD, "USD")
elif choice == "2":
    USD = float(input("Amount: "))
    USD_THB = USD * 35.5
    print("Convert to", USD_THB, "THB")