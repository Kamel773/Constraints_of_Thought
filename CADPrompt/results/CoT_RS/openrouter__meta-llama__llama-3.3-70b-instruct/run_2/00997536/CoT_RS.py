from cadquery import cq

# Create a sketch of a circle with the specified diameter and extrude it to form the cylinder
result = (cq.Workplane("XY")
           .circle(0.494096, forConstruction=False)
           .extrude(0.75)
           )

# Create a sketch of the octagon on the cylinder and negatively extrude it to create the octagonal hole within the cylinder
result = (result.faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .polygon(8, 0.39718, forConstruction=False)
           .cutThruAll()
           )

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")