from cadquery import cq

# Create a rectangle
rect = cq.Workplane("XY").rect(0.9, 1.5)

# Extrude the rectangle
extruded_rect = rect.extrude(0.75)

# Create a circular hole
hole = cq.Workplane("XY").circle(0.225).extrude(0.75)

# Position the hole in the middle of the rectangle, offset by 0.075 units from the center towards the left
hole = hole.translate((0.9/2 - 0.075 - 0.225, 1.5/2, 0))

# Subtract the hole from the extruded rectangle
result = extruded_rect.cut(hole)

# Save the result as an STL file
result.val().exportStl("CoT.stl")