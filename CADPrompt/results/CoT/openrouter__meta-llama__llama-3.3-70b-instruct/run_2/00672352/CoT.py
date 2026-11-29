from cadquery import cq

# Create a rectangular object with specific dimensions
rect = cq.Workplane("XY").rect(0.75, 0.375).extrude(0.015611)

# Create a small circular hole in the top right corner
hole = (cq.Workplane("XY")
         .moveTo(0.75 - 0.09375/2 - 0.015625, 0.375 - 0.09375/2 - 0.015625)
         .circle(0.09375/2)
         .extrude(0.015611))

# Subtract the hole from the rectangle
result = rect.cut(hole)

# Save the result as an STL file
result.val().exportStl("CoT.stl")