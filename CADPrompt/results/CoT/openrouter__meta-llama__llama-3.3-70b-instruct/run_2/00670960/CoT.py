from cadquery import cq

# Create a new CadQuery assembly
plate = cq.Workplane("XY").rect(0.75, 0.605769).extrude(0.018035)

# Sketch a slim, isosceles trapezium
trapezium = (cq.Workplane("XY")
                .moveTo(0.028846/2, 0.375/2)
                .lineTo(-0.028846/2, 0.375/2)
                .lineTo(-0.028846/2, -0.375/2)
                .lineTo(0.028846/2, -0.375/2)
                .close()
                .extrude(0.018035))

# Position the trapezium on the shorter edge of the rectangle
# The center of the trapezium is slightly to the right of the center of the shorter edge of the rectangle
combined = plate.union(trapezium.translate((0.75/2 - 0.028846/2 - 0.375/2, 0, 0)))

# Save the output as an STL file
combined.val().exportStl("CoT.stl")