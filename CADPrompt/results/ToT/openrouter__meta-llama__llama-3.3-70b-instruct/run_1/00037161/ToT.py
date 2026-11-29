from cadquery import cq

cq = cq
# Create a square with dimensions 1.5 units in length and width, and 0.0255 units in height
result = (cq.Workplane("XY")
           .rect(1.5, 1.5)
           .extrude(0.0255)
           # Create a smaller empty rectangle in the center of the square
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .rect(0.12, 0.24)
           .cutThruAll())

# Save the output with .val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")