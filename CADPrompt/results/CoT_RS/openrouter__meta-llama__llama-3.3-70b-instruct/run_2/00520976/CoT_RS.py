from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.75).extrude(0.25)

# Create a smaller square at the top-right corner of the original square
small_square = cq.Workplane("XY").rect(0.15, 0.15).translate((0.75- 0.15, 0.75 -0.15, 0.25)).extrude(-0.5)

# Subtract the smaller square from the original square
result = result.cut(small_square)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")