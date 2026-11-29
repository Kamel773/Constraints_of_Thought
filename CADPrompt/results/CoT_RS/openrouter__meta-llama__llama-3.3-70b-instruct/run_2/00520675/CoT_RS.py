from cadquery import cq

# Create a cylinder with a height of0.6 units and a diameter of 1.5 units
result = cq.Workplane("XY").circle(0.75).extrude(0.6)

# Shell the top face of the cylinder inward by0.075 units
result = result.faces(">Z").shell(-0.075)

# Translate the cylinder so that its base is centered at the origin
result = result.translate((0, 0, -0.3))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")