from cadquery import cq

# Create a rectangular prism centered at the origin
rect_prism = (cq.Workplane("XY")
                 .rect(0.61135, 0.36026)
                 .extrude(0.33843)
                 )

# Save the result as an STL file
rect_prism.val().exportStl("CoT.stl")