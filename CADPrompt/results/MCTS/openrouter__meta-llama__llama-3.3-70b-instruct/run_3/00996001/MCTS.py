from cadquery import cq

# Create a U-shaped sketch
result = (cq.Workplane("XY")
             .rect(0.083333, 0.416667)
             .extrude(0.025)
             .edges("<Z")
             .fillet(0.01)
             .workplane(offset=0.025)
             .moveTo(-0.166667, 0)
             .lineTo(-0.166667, -0.416667)
             .lineTo(0.166667, -0.416667)
             .lineTo(0.166667, 0)
             .close()
             .extrude(0.45)
           )

# Create a small circular hole at the center of the horizontal surface
result = (result
           .workplane(offset=0.475)
           .circle(0.06875).cutThruAll()
          )

# Export the result as an STL file
result.val().exportStl("MCTS.stl")