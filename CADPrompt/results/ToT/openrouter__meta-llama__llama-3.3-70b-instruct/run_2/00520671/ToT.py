from cadquery import cq

cq = cq
# Create the first cylinder
result = (cq.Workplane("XY")
           .circle(0.75)
           .extrude(0.06)
           )

# Create the second cylinder
result = (result
           .workplane(offset=0.03, centerOption='CenterOfMass')
           .circle(0.375)
           .extrude(0.375)
           )

# Cut off a small rectangle from the first cylinder
result = (result
           .workplane(offset=-0.03, centerOption='CenterOfMass')
           .rect(0.21, 0.45)
           .cutThruAll()
           .translate((0.12 + 0.105, 0))
           )

# Save the result to an STL file
result.val().exportStl("ToT.stl")