from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.25, 0.75).extrude(0.02)

# Draw two small circles on one end of the rectangle
result = result.faces("<Z").workplane().moveTo(0.1, 0.3).circle(0.035).moveTo(0.15, 0.3).circle(0.035)

# Extrude the circles upwards to form two small cylinders
result = result.extrude(0.04)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")