from cadquery import cq

# Create a new CADQuery assembly
result = cq.Workplane("XY").rect(0.25, 0.25).extrude(0.5)

# Export the result as an STL file
result.val().exportStl("ToT.stl")