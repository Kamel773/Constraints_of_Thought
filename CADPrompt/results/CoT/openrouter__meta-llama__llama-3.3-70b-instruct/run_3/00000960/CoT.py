from cadquery import cq

# Create the first rectangle
rect1 = cq.Workplane("XY").rect(0.75, 0.75).extrude(0.00195)

# Create the second rectangle
rect2 = cq.Workplane("XY").rect(0.281257, 0.0625).extrude(0.00195)

# Position the second rectangle to connect to the right edge of the first rectangle, starting halfway up its height
rect2 = rect2.translate((0.75, 0,0.00195/2))

# Combine both rectangles into a single part
combined_rect = rect1.union(rect2)

# Export the combined part as an STL file
combined_rect.val().exportStl("CoT.stl")