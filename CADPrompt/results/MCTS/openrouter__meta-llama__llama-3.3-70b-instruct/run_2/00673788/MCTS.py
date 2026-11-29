from cadquery import cq

# Create a square base with dimensions 1.5 by 1.5 units
result = cq.Workplane("XY").rect(1.5, 1.5)

# Extrude the square base to a height of 0.09375 units
result = result.extrude(0.09375)

# Cut out a right triangle from the bottom-right corner of the extruded square
triangle = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(1.125, 0)
    .lineTo(0, 1.3125)
    .close()
    .extrude(-0.09375)
)
result = result.cut(triangle.translate((0, 0, 0)))

# Export the final object as an STL file
result.val().exportStl("MCTS.stl")