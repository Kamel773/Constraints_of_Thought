from cadquery import cq

cq = cq

# Create a cylinder with a height of 0.6 units and a diameter of 1.5 units.
result = cq.Workplane("XY").circle(0.75).extrude(0.6)

# Shell the top face of the cylinder inward by 0.075 units to create the desired cavity.
result = result.faces(">Z").shell(-0.075)

# Translate the shelled cylinder so that its base is centered at the origin.
result = result.translate((0, 0, -0.3))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")