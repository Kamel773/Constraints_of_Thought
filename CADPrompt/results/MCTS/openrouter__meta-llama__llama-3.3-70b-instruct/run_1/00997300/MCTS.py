from cadquery import cq

# Create a large cylinder with a height of 0.375 units and a diameter of 1.5 units.
result = cq.Workplane("XY").circle(0.75).extrude(0.375)

# Create a central hole through the cylinder with a diameter of 0.1875 units.
result = result.faces("+Z").hole(0.09375)

# Create three smaller holes, each with a diameter of 0.1125 units, arranged in a triangular formation around the central hole and offset from the center by 0.24375 units towards the outer edge of the cylinder.
result = result.faces("+Z").hole(0.05625, 0.24375, 0)
result = result.faces("+Z").hole(0.05625, 0.24375, 120)
result = result.faces("+Z").hole(0.05625, 0.24375, 240)

# Assemble the final cylindrical object by combining the large cylinder, central hole, and three smaller holes into a single, cohesive 3D model.
result = result.val().exportStl("MCTS.stl")