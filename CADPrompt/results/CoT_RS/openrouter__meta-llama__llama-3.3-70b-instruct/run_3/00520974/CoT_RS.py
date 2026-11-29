from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.25, 0.25).extrude(0.5)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")