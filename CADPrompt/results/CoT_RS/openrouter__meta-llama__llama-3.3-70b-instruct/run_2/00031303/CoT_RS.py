from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.75).extrude(0.16071)

# Fillet the edges of the rectangle
result = result.edges("<>Z").fillet(0.03125)

# Create a semi-circle at the bottom of the rectangle
result = result.faces("<Z").wires().fillet(0.03125, None, True)

# Create a circular cutout at the center of the semi-circle
result = result.faces("<Z").hole(0.13393)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")