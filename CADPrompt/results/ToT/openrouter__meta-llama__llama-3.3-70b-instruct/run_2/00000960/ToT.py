from cadquery import cq

# Create the first rectangle
result = (cq.Workplane("XY")
           .rect(0.75, 0.75)
           .extrude(0.00195)
           )

# Create the second rectangle
result = (result
           .workplane(offset=0.00195/2)
           .moveTo(0.75, 0)
           .rect(0.281257, 0.0625)
           .cutThruAll()
           )

# Save the result to an STL file
result.val().exportStl("ToT.stl")