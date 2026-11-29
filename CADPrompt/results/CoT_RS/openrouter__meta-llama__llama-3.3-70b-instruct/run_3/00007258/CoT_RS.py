from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.19091, 0.01705).extrude(0.75)

# Position the prism so its center aligns with the origin
result = result.translate((0, 0, 0.75/2)).translate((-0.19091/2, -0.01705/2, 0))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")