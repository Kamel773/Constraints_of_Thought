from cadquery import cq

# Create a sketch of a circle with a radius of 0.27226 units to serve as the base of the cylinder.
result = cq.Workplane("XY").circle(0.27226).extrude(1.23718)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")