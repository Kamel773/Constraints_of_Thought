from cadquery import cq

# Create a rectangular prism
rect_prism = (cq.Workplane("XY")
                 .rect(1, 0.75)
                 .extrude(0.75)
                 )

# Create a hollow cylinder
hollow_cyl = (cq.Workplane("XY")
               .circle(0.25)
               .extrude(0.75)
               )

# Position the cylinder in the center of the rectangle
combined = rect_prism - hollow_cyl

# Export the result as an STL file
combined.val().exportStl("ToT.stl")