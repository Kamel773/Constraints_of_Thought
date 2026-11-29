from cadquery import cq

# Create a rectangle with specific dimensions
result = (cq.Workplane("XY")
           .rect(1.5, 0.40625)
           .extrude(0.023438)
           # Create three small cylindrical holes
           .faces("+Z")
           .hole(0.046875 / 2)
           # Position the first hole centered along the width near one end
           .workplane(offset=0.023438/2)
           .moveTo(0.242188 + 0.048699, 0.039062)
           .hole(0.046875 / 2)
           # Position the other two holes symmetrically placed near the opposite end
           .workplane(offset=0.023438/2)
           .moveTo(1.5 - (0.242228 + 0.048699), 0.039062)
           .hole(0.046875 / 2)
           .workplane(offset=0.023438/2)
           .moveTo(1.5 - (0.242228 + 0.048699), 0.40625 - 0.039062)
           .hole(0.046875 / 2)
           # Translate the entire part so that the base of the rectangle aligns with the origin in the Z-axis
           .translate((0, 0, 0.023438 / 2))
           )

result.val().exportStl("CoT.stl")