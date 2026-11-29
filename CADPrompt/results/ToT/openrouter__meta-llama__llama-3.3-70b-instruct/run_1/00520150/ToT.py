from cadquery import cq

cq = cq
# Create an L shaped object
L_shape = (cq.Workplane("XY")
            .rect(0.75, 0.75)
            .extrude(0.1875)
            .faces(">Z")
            .rect(0.75, 0.1875)
            .extrude(0.1875)
             )

# Save the L shaped object as an STL file
L_shape.val().exportStl("ToT.stl")