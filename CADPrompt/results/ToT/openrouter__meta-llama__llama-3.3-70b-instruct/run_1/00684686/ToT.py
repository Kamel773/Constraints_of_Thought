from cadquery import cq

# Create the main rectangle
result = (cq.Workplane("XY")
           .rect(0.231564, 0.028954)
           .extrude(0.926255)
           # Create a smaller rectangle for the hole
           .faces("<Z")
           .workplane(-0.005463)
           .rect(0.057786, 0.007238)
           .cutThruAll()
           # Adjust the position of the part
           .translate((-0.050509, -0.014477, 0.286873))
           )

# Export the result to an STL file
result.val().exportStl("ToT.stl")