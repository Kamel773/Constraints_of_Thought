from cadquery import cq

# Create a new CadQuery assembly
L_shaped_object = (cq.Workplane("XY")
                     .rect(0.75, 0.75)
                     .extrude(0.1875)
                     .edges("<Z")
                     .fillet(0.01)
                     .translate((0.75, 0, 0))
                     .union(cq.Workplane("XY")
                             .rect(0.75, 0.75)
                             .extrude(0.1875))
                     .translate((-0.75, 0, 0))
                     )

# Save the object as an STL file
L_shaped_object.val().exportStl("CoT_RS.stl")