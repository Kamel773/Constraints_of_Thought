from cadquery import cq

cq = cq
# Create a cylinder
result = (cq.Workplane("XY")
           .circle(1.31858 / 2)
           .extrude(0.468766)
           )
# Create a rectangular prism
result = (result
           .workplane(offset=0.468766)
           .rect(1.5, 0.1875)
           .extrude(0.075)
           )
# Save the result as an STL file
result.val().exportStl("ToT.stl")