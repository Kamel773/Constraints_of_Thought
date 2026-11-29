from cadquery import cq

# Sketch a right triangle with a base of 0.20312 units and a height of 0.20312 units in the X-Y plane.
result = (cq.Workplane("XY")
           .moveTo(0, 0)
           .lineTo(0.20312, 0)
           .lineTo(0, 0.20312)
           .close()
           .extrude(0.75)
           .rotate(cq.Vector(0, 1, 0), 90)  # Corrected the rotate function
           )

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")