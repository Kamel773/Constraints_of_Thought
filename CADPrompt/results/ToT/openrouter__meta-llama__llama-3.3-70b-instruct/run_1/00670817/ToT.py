from cadquery import cq

cq = cq
# Create a new CAD query
result = (cq.Workplane("XY")
           # Draw a circle with a diameter of 1.5 units
           .circle(0.75)
           # Extrude the circle vertically by 0.113636 units
           .extrude(0.113636)
           # Create a circular hole at the center of the cylinder
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           # Draw a circle with a diameter of 0.738636 units
           .circle(0.369318)
           # Extrude the circle vertically by 0.113636 units to create the hole
           .cutThruAll())
# Save the result as an STL file
result.val().exportStl("ToT.stl")