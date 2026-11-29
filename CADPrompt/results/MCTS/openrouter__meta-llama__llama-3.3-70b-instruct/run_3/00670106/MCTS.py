from cadquery import cq

# Create a sketch of a circle with a diameter of 1.5 units in the YZ-plane to serve as the base of the cylinder.
result = cq.Workplane("YZ").circle(0.75).extrude(0.440903, combine=True)

# Position the cylinder so that its axis is aligned with the X-axis, ensuring the specified orientation is achieved.
# Since the cylinder is already extruded along the X-axis, no further positioning is required.

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")