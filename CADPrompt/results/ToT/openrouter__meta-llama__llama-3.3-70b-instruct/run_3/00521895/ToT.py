from cadquery import cq

# Create a rectangular prism
rect_prism = (cq.Workplane("XY")
                 .rect(1, 0.75)
                 .extrude(0.75))

# Create a hollow cylinder
cyl = (cq.Workplane("XY")
       .circle(0.25)
       .extrude(0.75))

# Position the cylinder in the center of the rectangle
assembly = rect_prism - cyl

# Save the output as an STL file
assembly.val().exportStl("ToT.stl")