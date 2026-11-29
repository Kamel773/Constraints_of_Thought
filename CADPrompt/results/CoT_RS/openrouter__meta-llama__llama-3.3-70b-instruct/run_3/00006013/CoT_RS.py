from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.42, 0.75).extrude(0.015)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")