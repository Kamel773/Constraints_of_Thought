from cadquery import cq

cq = cq
# Create the larger rectangle
result = (cq.Workplane("XY")
           .rect(0.416808, 0.033235)
           .extrude(0.75)
           )

# Create the smaller rectangle
small_rect = (cq.Workplane("YZ")
               .rect(0.211685, 0.065736)
               .extrude(0.411987)
               .translate((0, 0.033235/2 + 0.065736/2 + 0.0065309, 0))
               )

# Combine the two rectangles
result = result.union(small_rect)

# Export the result to an STL file
result.val().exportStl("ToT.stl")