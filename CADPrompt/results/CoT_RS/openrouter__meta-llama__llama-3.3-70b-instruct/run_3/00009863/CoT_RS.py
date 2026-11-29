from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.5, 0.83721).extrude(0.07849)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")