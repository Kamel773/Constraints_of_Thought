from cadquery import cq

cq = cq

# Create a large cylinder with a height of 0.375 units and a diameter of 1.5 units
result = (cq.Workplane("XY")
             .circle(0.75).extrude(0.375)
             )

# Create a central hole through the cylinder with a diameter of 0.1875 units
result = result.faces("+Z").workplane().hole(0.09375)

# Create three smaller holes, each with a diameter of 0.1125 units, arranged in a triangular formation around the central hole
result = (result.faces("+Z").workplane()
             .move(0.24375, 0).hole(0.05625)
             )
result = (result.faces("+Z").workplane()
             .move(-0.121875, 0.211625).hole(0.05625)
             )
result = (result.faces("+Z").workplane()
             .move(-0.121875, -0.211625).hole(0.05625)
             )

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")