from cadquery import cq

# Create a rectangle with specific dimensions
result = (cq.Workplane("XY")
           .rect(1.5, 0.40625)
           .extrude(0.023438)
           # Create three small cylindrical holes
           .faces("<Z")
           .hole(0.046875 / 2)
           # Position the first hole centered along the width near one end
           .workplane(offset=0.023438)
           .center(0.75, 0.203125)
           .hole(0.046875 / 2)
           # Position the other two holes symmetrically near the opposite end
           .workplane(offset=0.023438)
           .center(0.75, 0.203125 + 2 * 0.048699)
           .hole(0.046875 / 2)
           )

# Adjust positions using padding values
result = (result
           .workplane(offset=0.023438)
           .center(0.242188 + 0.048699, 0.039062 + 0.203125)
           .hole(0.046875 / 2)
           .workplane(offset=0.023438)
           .center(1.5 - 0.242228 - 0.048699, 0.039062 + 0.203125)
           .hole(0.046875 / 2)
           )

# Translate the entire part to align with the origin in the Z-axis
result = result.translate((0, 0, -0.023438 / 2))

# Export to STL file
result.val().exportStl("ToT.stl")