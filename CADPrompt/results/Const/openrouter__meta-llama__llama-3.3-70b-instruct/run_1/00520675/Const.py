from cadquery import cq

# Create a cylinder with specified dimensions
result = cq.Workplane("XY").circle(0.75).extrude(0.6)

# Shell the top face of the cylinder inward by a specified amount
result = result.faces(">Z").shell(-0.075)

# Translate the cylinder so its base is centered at the origin
result = result.translate((0, 0, -0.3))

# Export the result as an STL file
result.val().exportStl("Const.stl")