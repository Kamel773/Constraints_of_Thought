from cadquery import cq

# Create a sketch of a long rectangle
rect = cq.Workplane("XY").rect(0.120604, 0.051687)

# Create a sketch of an isosceles trapezium
trap = cq.Workplane("XY").moveTo(0, 0).lineTo(0.051687, 0).lineTo(0.051687, 0.030312).lineTo(0, 0.030312).close()

# Extrude the shapes to create solids
rect = rect.extrude(0.75)
trap = trap.extrude(0.75)

# Combine the rectangle and trapezium
combined = rect.union(trap)

# Save the result as an STL file
combined.val().exportStl("CoT_RS.stl")