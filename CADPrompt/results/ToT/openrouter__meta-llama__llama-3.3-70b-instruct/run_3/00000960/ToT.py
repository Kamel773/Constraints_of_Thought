from cadquery import cq

# Create the first rectangle
result = (cq.Workplane("XY")
           .rect(0.75, 0.75)
           .extrude(0.00195))

# Create the second rectangle
small_rect = (cq.Workplane("XY")
               .rect(0.281257, 0.0625)
               .extrude(0.00195))

# Position the second rectangle
result = result.union(small_rect.translate((0.75, 0, 0.00195/2)))

# Export to STL
result.val().exportStl("ToT.stl")