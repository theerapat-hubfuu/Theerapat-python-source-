def calculate_triangle_area(Hight, base):
    """Calculates and displays triangle area"""
    area = Hight * base
    print(f"Triangle with Hight {Hight} and base {base}")
    print(f"Area = 0.5 * {Hight} × {base} = {area}")
    print()

print("Calculating rectangle areas:")
calculate_triangle_area(5, 3)
calculate_triangle_area(10, 7)

