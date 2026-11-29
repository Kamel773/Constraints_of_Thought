from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.5, 1.2).extrude(0.15)

# Create a large circular hole in the center
result = result.faces("+Z").hole(0.3375)

# Create two smaller circular holes on the left and right sides
result = result.faces("+Z").hole(0.0984, (1.5 - 0.033 - 0.0984), (1.2 / 2))
result = result.faces("+Z").hole(0.0984, (0.033 + 0.0984), (1.2 / 2))

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")