from cadquery import cq

# Create a hollow cylinder
result = (cq.Workplane("XY")
           .circle(0.3513375)
           .extrude(0.75)
           .faces(">Z")
           .circle(0.3020565)
           .cutThruAll())

# Cut out a sector of the hollow cylinder
result = (result
        .faces(">Z")
        .rect(0.702675, 0.75)
        .cutBlind(-0.702675))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")