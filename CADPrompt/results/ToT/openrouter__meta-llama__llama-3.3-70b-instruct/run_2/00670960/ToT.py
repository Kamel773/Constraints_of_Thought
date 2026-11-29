from cadquery import cq

# Create a new CADQuery assembly
# Note: The Assembly class has been removed from CadQuery since version 2.1.
# We can directly work with the Workplane object.
plate = cq.Workplane('XY').rect(0.75, 0.605769).extrude(0.018035)

# Sketch a slim, isosceles trapezium
trapezium = (
    cq.Workplane('XY')
   .moveTo(0.028846/2, 0.375/2)
   .lineTo(0.028846/2 + 0.375, 0.375/2)
   .lineTo(0.028846/2 + 0.375 - 0.028846, -0.375/2)
   .lineTo(0.028846/2 - 0.028846, -0.375/2)
   .close()
   .extrude(0.018035)
)

# Attach the base of the trapezium to the shorter edge of the rectangle
combined = plate.union(trapezium.translate((0.75/2 - 0.028846/2 - 0.375/2, 0, 0)))

# Export the combined shape as an STL file
combined.val().exportStl("ToT.stl")