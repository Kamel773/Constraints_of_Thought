from cadquery import cq

# Create a thin rectangular plate
plate = cq.Workplane('XY').rect(0.75, 0.605769).extrude(0.018035)

# Sketch a slim, isosceles trapezium
trapezium = (cq.Workplane('XY')
                .moveTo(0.375/2 - 28846/2/100000, 0.028846/2)
                .lineTo(0.375/2 + 28846/2/100000, 0.028846/2)
                .lineTo(0.375/2+ 0.028846/2 + 0.028846, -0.028846/2)
                .lineTo(0.375/2- 0.028846/2 + 0.028846, -0.028846/2)
                .close()
                .extrude(0.018035))

# Position the trapezium on the shorter edge of the rectangle, slightly to the right of the center
trapezium = trapezium.translate((0.75/2 - 0.375/2- 0.01, 0, 0))

# Combine the plate and the trapezium
result = plate.union(trapezium)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")