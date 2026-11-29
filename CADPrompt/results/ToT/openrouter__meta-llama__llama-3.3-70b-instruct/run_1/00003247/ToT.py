from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.7, 0.3).extrude(0.3)

# Save the output as an STL file
result.val().exportStl("ToT.stl")