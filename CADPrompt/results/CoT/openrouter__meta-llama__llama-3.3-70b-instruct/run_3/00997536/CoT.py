from cadquery import cq

# Create a sketch of a circle with the specified diameter and extrude it to form the cylinder
result = (cq.Workplane("XY")
           .circle(0.494096)
           .extrude(0.75)
           # Create a sketch of the octagon on the cylinder and negatively extrude it to create the octagonal hole within the cylinder
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .polygon(8, 0.39718)
           .extrude(-0.75, combine=True)
           )

# Save the output as an STL file
result.val().exportStl("CoT.stl")