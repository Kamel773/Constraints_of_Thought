from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.337772, 0.75).extrude(0.021792)

# Subtract a smaller rectangle from the center of the base
result = result.faces("+Z").workplane().rect(0.337772 - 2 * 0.01816, 0.75 - 2 * 0.01816).cutThruAll()

# Extrude the U-shaped sketch by a small amount
result = result.faces("+Z").workplane().rect(0.337772, 0.75).extrude(0.01)

# Save the result as an STL file
result.val().exportStl("CoT.stl")