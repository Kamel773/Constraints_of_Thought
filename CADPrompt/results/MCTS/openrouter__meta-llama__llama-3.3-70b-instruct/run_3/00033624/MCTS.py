from cadquery import cq

# Create a rectangle with a length of 0.21429 units and a width of 0.75 units as the base sketch.
result = (cq.Workplane("XY")
          .rect(0.21429, 0.75)
          .extrude(0.21429)
           )

# Create two cylindrical holes with a diameter of 0.05371 units, positioned close to each end of the rectangle with a padding of 0.048699 units from the edges to the center of the holes.
result = (result
          .faces("+Z")
          .fillet(0.01)
          .faces("-Z")
          .fillet(0.01)
          .cut(
               cq.Workplane("XY")
              .moveTo(0.048699 + 0.05371/2, 0.048699)
              .circle(0.05371/2)
              .extrude(-0.21429)
           )
          .cut(
               cq.Workplane("XY")
              .moveTo(0.21429 - (0.048699 + 0.05371/2), 0.048699)
              .circle(0.05371/2)
              .extrude(-0.21429)
           )
           )

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")