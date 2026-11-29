from cadquery import cq

# Create a rectangular block
result = (cq.Workplane("XY")
           .rect(0.47368, 0.31579)
           .extrude(0.75)
           )

# Position a cylinder above the midpoint of the rectangle and negatively extrude it
result = (result.faces("+Z")
           .workplane(-0.146132)
           .circle(0.098103)
           .cutThruAll()
           )

# Create a thin slit extending from the top of the circular hole to the shorter edge of the rectangle
result = (result.faces("+Z")
           .workplane(-0.146132)
           .rect(0.007895, 0.196206, centered=(True, False))
           .cutBlind(-0.196132)
           )

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")