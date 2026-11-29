from cadquery import cq

# Create a new CadQuery assembly is not needed in this case as we are creating a simple part
# Sketch a square in the X-Y plane with dimensions 0.75 units by 0.75 units
square = cq.Workplane("XY").rect(0.75, 0.75)

# Extrude the square along the Z-axis to a height of 0.25 units
extruded_square = square.extrude(0.25)

# Sketch another square at the top-right corner of the original square with dimensions approximately 0.15 units by 0.15 units
small_square = cq.Workplane("XY").rect(0.15, 0.15).translate((0.75- 0.15, 0.75 - 0.15, 0))

# Negatively extrude this smaller square by0.5units and then cut it from the main part
small_extruded_square = small_square.extrude(0.25)
result = extruded_square.cut(small_extruded_square)

# Save the result as an STL file
result.val().exportStl("CoT.stl")