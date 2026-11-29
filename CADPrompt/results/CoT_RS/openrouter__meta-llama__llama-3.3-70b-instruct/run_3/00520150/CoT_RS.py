from cadquery import cq

# Create a new CadQuery object
L_shaped_object = (cq.Workplane("XY")
                     .rect(0.75, 0.75)
                     .extrude(0.1875)
                     .faces("<Z")
                     .workplane()
                     .rect(0.75, 0.1875)
                     .extrude(0.1875)
                     .translate((0, 0.5625, 0))
                     .union(
                         cq.Workplane("XY")
                         .rect(0.75, 0.75)
                         .extrude(0.1875)
                     )
                     )

# Save the object as an STL file
L_shaped_object.val().exportStl("CoT_RS.stl")