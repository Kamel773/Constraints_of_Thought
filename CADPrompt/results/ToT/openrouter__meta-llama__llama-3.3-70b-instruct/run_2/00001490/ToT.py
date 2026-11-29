from cadquery import cq

cq = cq
# Create a new CAD query
result = (cq.Workplane("XY")
           # Create a cylinder with a height of 0.48649 units and a radius of 0.75 units
           .circle(0.75).extrude(0.48649)
           # Create a central circular cutout with a diameter of 0.243243243243244 units
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .circle(0.121621621621622)
           # Cut out the circular cutout through the entire height of the cylinder
           .cutThruAll()
           )
# Save the output as an STL file
result.val().exportStl("ToT.stl")