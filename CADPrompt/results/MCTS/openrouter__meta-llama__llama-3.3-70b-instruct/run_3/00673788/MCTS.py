from cadquery import cq

# Create a square base with dimensions 1.5 by 1.5 units
result = cq.Workplane("XY").rect(1.5, 1.5)

# Extrude the square base to a height of 0.09375 units
result = result.extrude(0.09375)

# Cut out a right triangle from the bottom-right corner of the extruded square
result = result.faces("<Z").workplane().moveTo(1.5 - 1.3125, 0).lineTo(1.5, 0).lineTo(1.5, 1.5 - 1.125).close().cutThruAll()

# Export the result as an STL file
result.val().exportStl("MCTS.stl")