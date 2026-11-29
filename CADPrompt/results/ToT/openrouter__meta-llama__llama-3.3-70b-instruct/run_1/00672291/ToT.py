from cadquery import cq

cq = cq

# Create a new CADQuery assembly
result = cq.Workplane("XY").moveTo(0, 0).line(0.75, 0).line(0, 0.3).line(-0.015, 0).line(0, -0.3).close().extrude(0.015)

# Create the top extension
extension = cq.Workplane("XY").moveTo(0, 0.3).rect(0.15, 0.015).extrude(0.015)

# Combine the main body and the top extension
result = result.union(extension)

# Save the result as an STL file
result.val().exportStl("ToT.stl")