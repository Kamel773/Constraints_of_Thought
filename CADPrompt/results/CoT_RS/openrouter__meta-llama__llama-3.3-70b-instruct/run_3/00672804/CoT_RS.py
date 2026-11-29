from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.1125)

# Create a small hole in the center of the square
result = result.faces("+Z").hole(0.075)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")