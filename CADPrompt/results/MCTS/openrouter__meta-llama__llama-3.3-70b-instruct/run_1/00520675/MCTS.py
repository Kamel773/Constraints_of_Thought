from cadquery import cq

cq.UnitSystem = 'mm'

# Create a cylinder with a height of 0.6 units and a diameter of 1.5 units.
result = cq.Workplane("XY").circle(0.75).extrude(0.6)

# Shell the top face of the cylinder inward by 0.075 units.
result = result.faces(">Z").shell(-0.075)

# Translate the shelled cylinder so that its base is centered at the origin.
result = result.translate((0, 0, -0.3))

# Verify the cylinder's dimensions and shelled top face are accurately positioned at the origin for final inspection.
result.val().exportStl("MCTS.stl")