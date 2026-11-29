from cadquery import cq

diameter = 0.955953
width = 0.295686
base_length = 0.163062
offset = 0.698688
translation_vector = (0, width/2, -0.272116)

# Step 1: Draw a circle with the specified diameter
circle = cq.Workplane("XY").circle(diameter/2)

# Step 2: Calculate the height of the trapezium
height = diameter - offset

# Step 3: Create a small isosceles trapezium with the specified base length and calculated height
trapezium = (cq.Workplane("XY")
               .rect(base_length, height, centered=True)
               )

# Step 4: Cut out the trapezium from the top of the circle
# The error occurs because the circle is a 2D object and cannot be subtracted by another 2D object directly.
# We need to extrude the circle first to make it a 3D object.
circle_3d = circle.extrude(width)

# Then we can subtract the trapezium from the circle.
# However, the trapezium is also a 2D object, so we need to extrude it first as well.
trapezium_3d = trapezium.extrude(width)

circle_sector = circle_3d - trapezium_3d

# Step 5: The circle_sector is already a 3D object, so we don't need to extrude it again.
# Step 6: Translate the cylinder to center it appropriately
final_cylinder = circle_sector.translate(translation_vector)

final_cylinder.val().exportStl("Const.stl")