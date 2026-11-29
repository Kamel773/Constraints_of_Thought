from cadquery import cq

# Create a rectangle with specific dimensions
result = (cq.Workplane("XY")
           .rect(1.5, 0.40625)
           .extrude(0.023438)
           # Create three small cylindrical holes
           .faces("+Z")
           .hole(0.046875 / 2)
           # Position the first hole near one end
           .faces("+Z")
           .workplane(offset=-0.242188)
           .hole(0.046875 / 2)
           # Position the second and third holes symmetrically near the opposite end
           .faces("+Z")
           .workplane(offset=-0.242188 + 2 * 0.048699)
           .hole(0.046875 / 2)
           # Adjust the positions using the padding values
           .translate((0, 0, 0.023438 / 2))
           )

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")