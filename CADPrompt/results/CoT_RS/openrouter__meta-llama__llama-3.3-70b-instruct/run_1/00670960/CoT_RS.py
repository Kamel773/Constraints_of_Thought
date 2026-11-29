from cadquery import cq

# Create a new CadQuery assembly
# assembly = cq.Assembly()  # This line is not necessary for this script

# Create a thin rectangular plate
plate = cq.Workplane("XY").rect(0.75, 0.605769).extrude(0.018035)

# Sketch a slim, isosceles trapezium
trapezium = (cq.Workplane("XY")
                .moveTo(0.187885, -0.028846)
                .lineTo(0.187885, 0.028846)
                .lineTo(-0.187885, 0.028846)
                .lineTo(-0.187885, -0.028846)
                .close()
                .extrude(0.018035))

# Attach the base of the trapezium to the shorter edge of the rectangle
combined = plate.union(trapezium.translate((0, -0.302885, 0)))

# Save the result as an STL file
result = combined.val().exportStl("CoT_RS.stl")