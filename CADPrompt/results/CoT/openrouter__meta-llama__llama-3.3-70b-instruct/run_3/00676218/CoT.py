from cadquery import cq

# Create the first square
square1 = (cq.Workplane("XY")
              .rect(1.5, 1.5)
              .extrude(0.023438))

# Create the second square with reduced dimensions
square2 = (cq.Workplane("XY")
              .rect(1.5 - 2 * 0.05625, 1.5 - 2 * 0.05625)
              .extrude(0.023438))

# Combine the two squares, positioning the second on top of the first
result = square1.union(square2.translate((0, 0,0.023438)))

# Save the result as an STL file
result.val().exportStl("CoT.stl")