from cadquery import cq

# Sketch a long rectangle
rect = (cq.Workplane("XY")
           .rect(0.647727, 0.051136)
           .extrude(0.025568))

# Sketch two small squares
square_length = 0.647727 / 16
square_height = 0.025568 / 3
square1 = (cq.Workplane("XY")
            .rect(square_length, 0.051136)
            .extrude(square_height))

square2 = (cq.Workplane("XY")
            .rect(square_length, 0.051136)
            .extrude(square_height))

# Position the squares symmetrically on the center of the rectangle's shorter edges
result = (rect
         .union(square1.translate((0.647727/2 - square_length/2, 0, 0.025568 - square_height)))
         .union(square2.translate((-(0.647727/2 - square_length/2), 0, 0.025568 - square_height))))

# Save the output as an STL file
result.val().exportStl("CoT.stl")