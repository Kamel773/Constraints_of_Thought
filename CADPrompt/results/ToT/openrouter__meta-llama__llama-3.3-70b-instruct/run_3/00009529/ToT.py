from cadquery import cq

cq = cq
# Create the main rectangle
result = (cq.Workplane("XY")
           .rect(1.5, 0.55102)
           .extrude(0.08347)
           )
# Create the square on the right
right_square = (cq.Workplane("XY")
                .rect(0.438776, 0.438776)
                .extrude(0.280162)
                .translate((0.75 - 0.438776/2, 0, 0))
                )
# Create the square on the left
left_square = (cq.Workplane("XY")
               .rect(0.331633, 0.331633)
               .extrude(0.127551)
               .translate((-0.75 + 0.331633/2, 0, 0))
               )
# Combine the shapes
result = result.union(right_square)
result = result.union(left_square)
# Export the result
result.val().exportStl("ToT.stl")