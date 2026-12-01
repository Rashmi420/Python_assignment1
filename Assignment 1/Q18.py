# Calculate volume of a cube and a cuboid
side = float(input("Enter side of cube: "))
cube_volume = side ** 3
length = float(input("Enter length of cuboid: "))
breadth = float(input("Enter breadth of cuboid: "))
height = float(input("Enter height of cuboid: "))
cuboid_volume = length * breadth * height
print("Volume of cube =", cube_volume)
print("Volume of cuboid =", cuboid_volume)
