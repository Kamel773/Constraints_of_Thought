from cadquery import cq

cq = cq
# Create a sketch of a circle with the specified diameter and extrude it to form the cylinder
result = (cq.Workplane("XY")
           .circle(0.494096, forConstruction=False)
           .extrude(0.75)
           # Create a sketch of the octagon on the cylinder and negatively extrude it to create the octagonal hole within the cylinder
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .polygon(8, 0.39718, forConstruction=False)
           .extrude(-0.75, combine=False)
           )

result.val().exportStl("ToT.stl")