from cadquery import cq

# Create a sketch of the rectangle
rect = cq.Workplane("XY").rect(0.25, 0.75)

# Extrude the sketch of the rectangle to a height of 0.02 units
base = rect.extrude(0.02)

# Draw two small circles on one end of the rectangle
circles = cq.Workplane("XY").moveTo(0.1, 0.35).circle(0.035).moveTo(0.1, 0.45).circle(0.035)

# Extrude the circles upwards by the cylinder's height to form two small cylinders
cylinders = circles.extrude(0.04)

# Combine the base and the cylinders
result = base.union(cylinders)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")