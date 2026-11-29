from cadquery import cq

# Create the first rectangular base plate with specified dimensions.
first_rect = (cq.Workplane("XY")
                 .rect(0.75, 0.75)
                 .extrude(0.00195))

# Create the second smaller rectangular plate with specified dimensions.
second_rect = (cq.Workplane("XY")
                 .rect(0.281257, 0.0625)
                 .extrude(0.00195))

# Position the second rectangle to connect to the right edge of the first rectangle.
# and place it halfway up the height of the first rectangle.
result = (first_rect
           .union(second_rect.translate((0.75, 0, 0.000975))))

# Save the result as an STL file
result.val().exportStl("Const.stl")