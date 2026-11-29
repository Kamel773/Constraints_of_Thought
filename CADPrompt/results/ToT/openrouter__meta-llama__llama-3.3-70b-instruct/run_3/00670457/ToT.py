from cadquery import cq

# Create a sketch of a long rectangle
rect = cq.Workplane("XY").rect(0.051687, 0.120604)

# Create a sketch of an isosceles trapezium
trap = cq.Workplane("XY").moveTo(0, 0).lineTo(0.051687, 0).lineTo(0.051687, 0.060302).lineTo(0, 0.060302).close()

# Extrude the shapes to create solids
rect_extruded = rect.extrude(0.75)
trap_extruded = trap.extrude(0.75)

# Combine the rectangle and trapezium
combined = rect_extruded.union(trap_extruded)

# Save the output as an STL file
combined.val().exportStl("ToT.stl")