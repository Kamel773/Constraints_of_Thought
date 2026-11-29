from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.86802, 0.86802)

# Draw a semi-circle with a diameter of 0.86802 units
semicircle = cq.Workplane("XY").moveTo(0, 0.86802).threePointArc((0, 0.43401), (0.43401, 0.43401))

# Combine the square and semi-circle
combined = result.union(semicircle.mirror(cq.Plane.XZ))  # Changed back to XZ to fix the mirror function

# Extrude the sketch to a height of 0.152284 units
extruded = combined.extrude(0.152284)

# Save the output with .val().exportStl("CoT_RS.stl")
result = extruded.val()
result.exportStl("CoT_RS.stl")