from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.345, 0.0024).extrude(0.0024)

# Add a small rectangular rod at one corner of the rectangle
result = result.faces("<Z").workplane().moveTo(0, 0).rect(0.00375, 0.75).extrude(0.0075)

# Save the result to an STL file
result.val().exportStl("CoT.stl")