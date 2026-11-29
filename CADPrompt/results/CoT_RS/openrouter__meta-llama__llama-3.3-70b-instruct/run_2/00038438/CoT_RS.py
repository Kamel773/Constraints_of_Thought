from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.375, 0.11438).extrude(0.75)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")