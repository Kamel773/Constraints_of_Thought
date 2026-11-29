from cadquery import cq

# Create a new CadQuery assembly
result = cq.Assembly()

# Draw a U-shaped sketch
U_shape = (cq.Workplane("XY").rect(0.75, 0.199115).extrude(0.165929) 
            - cq.Workplane("XY").rect(0.55, 0.49115).extrude(0.165929))

# Create two square sketches
square_left = cq.Workplane("XY").rect(0.126106, 0.225664).val().translate((0,0.037272))
square_right = cq.Workplane("XY").rect(0.126106, 0.225664).val().translate((0.623894, -0.037272))

# Extrude the squares along the Z-axis
square_left_extruded = square_left.extrude(0.165929)
square_right_extruded = square_right.extrude(0.165929)

# Add the U-shaped object and the squares to the assembly
result = result.add(U_shape)
result = result.add(square_left_extruded)
result = result.add(square_right_extruded)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")