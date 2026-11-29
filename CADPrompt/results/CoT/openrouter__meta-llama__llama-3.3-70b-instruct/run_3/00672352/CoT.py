from cadquery import cq

# Create a rectangle with the specified dimensions
rect = cq.Workplane("XY").rect(0.75, 0.375).extrude(0.015611)

# Create a small circular hole
hole = cq.Workplane("XY").circle(0.09375/2).extrude(0.015611)

# Position the hole in the top right corner with the specified padding
hole = hole.translate((0.75 - 0.09375/2 - 0.015625, 0.375 - 0.09375/2 - 0.015625, 0))

# Subtract the hole from the rectangle
result = rect.cut(hole)

# Save the result as an STL file
result.val().exportStl("CoT.stl")