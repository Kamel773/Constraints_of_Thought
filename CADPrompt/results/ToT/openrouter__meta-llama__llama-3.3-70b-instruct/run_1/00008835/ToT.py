from cadquery import cq

cq = cq
# Create a new CADQuery assembly
result = (cq.Workplane("XY").rect(0.02812, 0.02812).extrude(0.75))
# Save the result as an STL file
result.val().exportStl("ToT.stl")