from cadquery import cq

# Create a rectangle
rect = cq.Workplane("XY").rect(0.9, 1.5)

# Extrude the rectangle
rect = rect.extrude(0.75)

# Add a circular hole with a diameter of 0.45 units in the middle of the rectangle
# The hole is slightly closer to the left side, offset by 0.075 units from the center towards the left
hole = cq.Workplane("XY").circle(0.225).extrude(0.75)
result = rect - hole.translate([(0.9 / 2) - 0.075 - 0.225, (1.5 / 2), 0])

# Save the output with.val().exportStl("CoT_RS.stl")
result.val().exportStl("CoT_RS.stl")