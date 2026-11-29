from cadquery import cq

# Create a short, wide cylinder
result = (cq.Workplane("XY")
           .circle(0.651607 / 2)
           .extrude(0.325804)
           )

# Add a rectangular block extruding outwards from the top, center
result = (result.faces(">Z")
                 .workplane(centerOption="CenterOfMass")
                 .rect(0.839006, 0.201998)
                 .extrude(0.065161)
                 .translate((0, 0, 0.325804 - 0.065161 / 2))
                 )

# Save the result as an STL file
result.val().exportStl("CoT.stl")