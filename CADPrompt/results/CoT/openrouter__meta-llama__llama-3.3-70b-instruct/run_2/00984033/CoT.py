from cadquery import cq

# Define the rectangle
plate = cq.Workplane("XY").rect(1.5, 0.017559).extrude(0.546823)

# Define the circular hole
hole = cq.Workplane("XY").circle(0.301003 / 2).extrude(0.546823)

# Cut out the first hole
plate = plate.cut(hole.translate((0.446488, 0.050167, 0)))

# Cut out the subsequent holes
for i in range(1, 3):
    plate = plate.cut(hole.translate((0.446488 + i * (0.301003 + 0.050167), 0.050167, 0)))

# Rotate the final part
plate = plate.rotate((0, 0, 0), (0, 0, 1), 180)

# Export the result as STL
plate.val().exportStl("CoT.stl")