from cadquery import cq

# Draw a sketch of a long vertical rectangle and extrude it to a height of 0.9 meters
vertical_rect = (cq.Workplane("XY")
                  .rect(0.036, 0.0135)
                  .extrude(0.9))

# Draw a sketch of a smaller horizontal rectangle
horizontal_rect = (cq.Workplane("XY")
                   .rect(0.24, 0.0135)
                   .extrude(0.036))

# Position the horizontal rectangle 0.15 meters below the top of the vertical rectangle
horizontal_rect = horizontal_rect.translate((0,0, 0.9 - 0.15))

# Combine the vertical and horizontal rectangles into a single object
result = vertical_rect.union(horizontal_rect)

# Save the result as an STL file
result.val().exportStl("CoT.stl")