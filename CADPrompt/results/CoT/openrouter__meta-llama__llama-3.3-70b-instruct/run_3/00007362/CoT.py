from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.06429).extrude(0.03929)

# Position the prism so its center aligns with the origin
result = result.translate((0, 0, -0.03929/2)).translate((-(0.75/2), -(0.06429/2), 0))

# Save the output as an STL file
result.val().exportStl("CoT.stl")