from cadquery import cq

# Create the first cylinder
result = (cq.Workplane("XY")
           .circle(0.75)
           .extrude(0.06)
           )

# Create the second cylinder
result = result.union(cq.Workplane("XY")
                       .circle(0.375)
                       .extrude(0.375)
                       )

# Cut off a small rectangle from the first cylinder
result = result.cut(cq.Workplane("XY")
                   .rect(0.21, 0.45)
                   .extrude(0.06)
                   .translate((0.37, 0))
                   )

# Export the result as an STL file
result.val().exportStl("Const.stl")