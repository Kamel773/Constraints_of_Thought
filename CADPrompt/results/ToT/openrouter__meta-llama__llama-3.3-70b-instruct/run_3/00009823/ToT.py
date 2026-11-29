from cadquery import cq

# Create a new CADQuery assembly
result = cq.Workplane("XY").polygon(6, 1.5).extrude(0.016238)

# Export the result to an STL file
result.val().exportStl("ToT.stl")