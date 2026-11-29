from cadquery import cq

# Step 1: Create the first rectangular base plate with specified dimensions.
first_rect = (cq.Workplane("XY")
                   .rect(0.75, 0.75)
                   .extrude(0.00195))

# Step 2: Create the second smaller rectangle with specified dimensions.
second_rect = (cq.Workplane("XY")
                   .rect(0.281257, 0.0625)
                   .extrude(0.00195))

# Step 3: Position the second rectangle to connect to the right edge of the first rectangle.
combined = (first_rect
             .union(second_rect.translate((0.75, 0, 0.000975))))

# Step 4: Combine the two rectangles into a single object and export as STL.
result = combined.val()
result.exportStl("Const.stl")