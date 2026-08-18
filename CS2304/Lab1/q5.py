import math

side_a = int(input("Enter side a: "))
side_b = int(input("Enter side b: "))
side_c = int(input("Enter side c: "))

semi_peri = (side_a + side_b + side_c) / 2

area = math.sqrt(
    semi_peri
    * (semi_peri - side_a)
    * (semi_peri - side_b)
    * (semi_peri - side_c)
)

print(f"Area of the triangle = {area:.2f}")
