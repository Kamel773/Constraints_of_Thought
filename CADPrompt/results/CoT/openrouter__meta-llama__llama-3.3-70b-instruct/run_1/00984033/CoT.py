from cadquery import cq

# Define the rectangle
rect = cq.Workplane("XY").rect(1.5, 0.017559).extrude(0.546823)

# Define the circular hole
hole = cq.Workplane("XY").circle(0.301003 / 2).extrude(0.546823)

# Cut out the first hole
result = rect.cut(hole.translate((0.446488, 0.050167, 0)))

# Cut out the second and third holes, spaced apart by the diameter plus 0.050167 units
result = result.cut(hole.translate((0.446488 + 0.301003 + 0.050167, 0.050167, 0)))
result = result.cut(hole.translate((0.446488 + 2 * (0.301003 + 0.050167), 0.050167, 0)))

# Rotate the final part 180 degrees around the Z-axis
result = result.rotate((0, 0, 0), (0, 0, 1), 180)

# Save the output as an STL file
result.val().exportStl("CoT.stl")