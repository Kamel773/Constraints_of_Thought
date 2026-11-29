from cadquery import cq

# Create a new CadQuery object
L_shape = (cq.Workplane("XY")
             .rect(0.75, 0.75)
             .extrude(0.1875)
             .faces("<Z")
             .workplane()
             .rect(0.75, 0.1875)
             .extrude(0.1875)
             .translate((0, 0.5625, 0))
             .union(cq.Workplane("XY")
                    .rect(0.75, 0.75)
                    .extrude(0.1875))
             )

# Export the object as an STL file
L_shape.val().exportStl("CoT.stl")