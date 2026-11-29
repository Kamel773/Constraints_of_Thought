from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.4).extrude(0.2375)

# Add a circular hole at the center of the rectangle
result = result.faces("<Z").workplane().hole(0.059375)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")