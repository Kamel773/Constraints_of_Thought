from cadquery import cq

# Create a new CadQuery assembly
thermometer = cq.Workplane("XY").circle(0.075).extrude(0.0375)

# Add a long rectangle at the top edge of the circle
thermometer = thermometer.faces("<Z").workplane().rect(0.691425, 93715).extrude(0.02625)

# Rotate the entire assembly for proper orientation
thermometer = thermometer.rotate((0, 0, 0), (0, 1, 0), 90)

# Save the output as an STL file
thermometer.val().exportStl("CoT_RS.stl")