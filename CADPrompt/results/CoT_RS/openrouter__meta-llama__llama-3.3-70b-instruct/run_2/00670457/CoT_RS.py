from cadquery import cq

# Create a sketch of a long rectangle
rect = cq.Workplane("XY").rect(0.051687, 0.120604).extrude(0.75)

# Create a sketch of an isosceles trapezium
trapezium = (cq.Workplane("XY").moveTo(0, 0).lineTo(0.051687, 0).lineTo(0.061687, 0.05).lineTo(0, 0.05).close()).extrude(0.75)

# Combine the rectangle and trapezium
combined = rect.union(trapezium)

# Save the result as an STL file
combined.val().exportStl("CoT_RS.stl")