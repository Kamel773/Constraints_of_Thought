from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
rect_length = 0.75
rect_width = 0.605769
rect = cq.Workplane("XY").rect(rect_length, rect_width)

# Step 2: Sketch a slim, isosceles trapezium with specified base length and side lengths.
trapezium_base_length = 0.375
trapezium_side_length = 0.028846
trapezium_base_angle = 45
trapezium = (
    cq.Workplane("XY")
   .moveTo(trapezium_base_length / 2, 0)
   .lineTo(trapezium_base_length / 2 + trapezium_side_length * cq.math.cos(cq.math.radians(trapezium_base_angle)), trapezium_side_length * cq.math.sin(cq.math.radians(trapezium_base_angle)))
   .lineTo(-trapezium_base_length / 2 + trapezium_side_length * cq.math.cos(cq.math.radians(trapezium_base_angle)), trapezium_side_length * cq.math.sin(cq.math.radians(trapezium_base_angle)))
   .lineTo(-trapezium_base_length / 2, 0)
   .close()
)

# Step 3: Position the trapezium on the shorter edge of the rectangle, slightly to the right of its center.
trapezium_center_x = rect_width / 2 + 0.05
trapezium = trapezium.translate((trapezium_center_x, 0))

# Step 4: Extrude the entire sketch by a small amount to create a 3D object.
extursion_height = 0.018035
rect = rect.extrude(extursion_height)
trapezium = trapezium.extrude(extursion_height)
result = (
    rect
   .union(trapezium)
)

# Export the result as an STL file
result.val().exportStl("Const.stl")