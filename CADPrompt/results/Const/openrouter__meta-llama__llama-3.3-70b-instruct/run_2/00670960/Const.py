from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 0.75
width = 0.605769
height = 0.0
rect = cq.Workplane("XY").rect(length, width).extrude(0.01) # extrude the rectangle by a small amount to create a solid

# Step 2: Sketch a slim, isosceles trapezium with specified base length and angular sides.
trapezium_base_length = 0.375
trapezium_angular_side_length = 0.028846
trapezium_base_angle = 45
trapezium = (
    cq.Workplane("XY")
    .moveTo(-trapezium_base_length/2, 0)
    .lineTo(-trapezium_base_length/2 + trapezium_angular_side_length, trapezium_angular_side_length)
    .lineTo(trapezium_base_length/2 - trapezium_angular_side_length, trapezium_angular_side_length)
    .lineTo(trapezium_base_length/2, 0)
    .close()
)

# Step 3: Position the trapezium on the shorter edge of the rectangle, slightly to the right of its center.
trapezium_center_x = width / 2 + 0.05
trapezium_center_y = 0
trapezium = trapezium.translate((trapezium_center_x, trapezium_center_y))

# Step 4: Extrude the sketch by a small amount to create a 3D object.
extrusion_height = 0.018035
trapezium = trapezium.extrude(extrusion_height) # extrude the trapezium to create a solid
result = (
    rect
    .union(trapezium)
)

# Export the result as an STL file
result.val().exportStl("Const.stl")