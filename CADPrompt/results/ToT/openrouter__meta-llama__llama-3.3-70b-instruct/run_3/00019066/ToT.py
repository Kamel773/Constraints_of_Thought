from cadquery import cq

cq = cq
# Create a rectangle
result = (cq.Workplane("XY")
           .rect(0.345, 0.0024)
           .extrude(0.0075))
# Add a small rectangular rod at one corner of the rectangle
result = (result
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .moveTo(-0.1725, -0.0012)
           .rect(0.00375, 0.0075)
           .extrude(0.0225))
# Save the output as STL file
result.val().exportStl("ToT.stl")