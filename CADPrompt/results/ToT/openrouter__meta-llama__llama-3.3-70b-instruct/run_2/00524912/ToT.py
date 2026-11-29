from cadquery import cq

cq = cq
# Define the larger rectangle
larger_rect = (cq.Workplane("XY")
                .rect(0.416808, 0.033235)
                .extrude(0.75))

# Define the smaller rectangle
smaller_rect = (cq.Workplane("YZ")
                .rect(0.211685, 0.065736)
                .extrude(0.411987))

# Position the smaller rectangle
assembled = (larger_rect
            .union(smaller_rect
                   .translate((0, -0.033235/2 + 0.065736/2 + 0.0065309, 0))))

# Export the result as an STL file
assembled.val().exportStl("ToT.stl")