from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.0075).extrude(0.075)

# Position the prism so its center aligns with the origin
result = result.translate((0, 0, -0.075/2)).translate((-0.75/2, -0.0075/2, 0))

# Save the result to an STL file
result.val().exportStl("CoT.stl")