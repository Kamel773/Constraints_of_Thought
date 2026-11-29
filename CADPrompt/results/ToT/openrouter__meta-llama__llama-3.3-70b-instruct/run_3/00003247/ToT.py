from cadquery import cq

# Create a new CADQuery assembly
result = cq.Workplane("XY").rect(0.7, 0.3).extrude(0.3)

# Export the result as an STL file
result.val().exportStl("ToT.stl")