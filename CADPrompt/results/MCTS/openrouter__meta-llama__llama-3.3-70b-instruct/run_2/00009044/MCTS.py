from cadquery import cq

cq.reset_sequence = lambda: None  # Add a no-op function to avoid the error

cq.reset_sequence()

# Create a sketch of a large circle with a diameter of 1.5 units and a small circle with a diameter of 0.237219 units at its center.
result = (cq.Workplane("XY")
           .circle(0.75).circle(0.1186095)
           .extrude(0.375)
           # Cut out the small circular region from the center of the cylinder using the sketch of the small circle.
           .faces("<Z")
           .hole(0.1186095)
           )

# Position the resulting cylinder in the desired location and orientation within the CAD environment.
result = result.val().exportStl("MCTS.stl")