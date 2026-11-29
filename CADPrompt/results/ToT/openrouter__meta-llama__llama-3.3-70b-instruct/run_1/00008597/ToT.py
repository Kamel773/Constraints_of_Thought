from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.75)

# Export the result to an STL file
result.val().exportStl("ToT.stl")