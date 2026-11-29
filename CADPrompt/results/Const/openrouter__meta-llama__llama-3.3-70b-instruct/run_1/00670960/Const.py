from cadquery import cq

# Create a rectangular base plate with specified dimensions.
rect_length = 0.75
rect_width = 0.605769
rect = cq.Workplane('XY').rect(rect_length, rect_width)

# Sketch a slim, isosceles trapezium with specified base length and side lengths.
trapezium_base = 0.375
trapezium_side = 0.028846
trapezium_base_angle = 45
trapezium = (
    cq.Workplane('XY')
    .moveTo(trapezium_base/2, 0)
    .lineTo(trapezium_base/2 + trapezium_side, -trapezium_side)
    .lineTo(-trapezium_base/2 + trapezium_side, -trapezium_side)
    .lineTo(-trapezium_base/2, 0)
    .close()
)

# Position the trapezium on the shorter edge of the rectangle, offset to the right.
trapezium_center_x = (rect_width - trapezium_base) / 2
trapezium_center_y = 0
trapezium = trapezium.translate((trapezium_center_x, trapezium_center_y))

# Combine the rectangle and trapezium sketches.
combined_sketch = rect.add(trapezium)

# Extrude the combined sketch of the rectangle and trapezium to create a 3D object.
extrusion_height = 0.018035
result = combined_sketch.extrude(extrusion_height)

# Export the result as an STL file.
result.val().exportStl('Const.stl')