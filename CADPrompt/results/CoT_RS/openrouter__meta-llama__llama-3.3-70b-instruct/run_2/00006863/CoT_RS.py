from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.66788, 0.75).extrude(0.32847)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")