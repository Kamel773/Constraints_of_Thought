from cadquery import cq

# Create the rectangular plate
plate = cq.Workplane('XY').rect(0.75, 0.605769).extrude(0.018035)

# Create the trapezium sketch
trapezium = (cq.Workplane('XY')
              .moveTo(0.028846, 0)
              .lineTo(0.375 - 0.028846, 0)
              .lineTo(0.375 / 2 + 0.028846, 0.028846)
              .lineTo(0.028846, 0.028846)
              .close()
              .extrude(0.018035))

# Position the trapezium on the plate
# Calculate the position of the trapezium
x_pos = 0.75 / 2 - 0.375 / 2 + 0.028846
y_pos = 0.605769 / 2 - 0.028846 / 2
trapezium = trapezium.translate((x_pos, y_pos, 0))

# Add the trapezium to the plate
result = plate.union(trapezium)

# Save the result to an STL file
result.val().exportStl('CoT_RS.stl')