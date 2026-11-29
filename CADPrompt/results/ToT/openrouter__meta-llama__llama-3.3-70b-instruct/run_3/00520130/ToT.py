from cadquery import cq

cq = cq
# Create the initial rectangle
result = (cq.Workplane("XY")
           .rect(1.05, 0.375)
           .extrude(0.9))
# Create the smaller rectangles and attach them to the sides
result = (result.faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .rect(0.6, 0.15)
           .extrude(-0.9, combine=False))
result = (result.faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .rect(0.6, 0.15)
           .extrude(-0.9, combine=False))
# Save the result as an STL file
result.val().exportStl("ToT.stl")