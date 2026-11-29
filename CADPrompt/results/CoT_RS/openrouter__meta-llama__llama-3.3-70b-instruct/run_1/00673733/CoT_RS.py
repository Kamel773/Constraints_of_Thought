from cadquery import cq

# Create the first cylinder
radius = 0.1249725
height = 0.75
z_translation = 0.125404
cyl1 = cq.Workplane("XY").circle(radius).extrude(height)

# Create the second cylinder, translated along the Z-axis
cyl2 = (cq.Workplane("XY")
       .circle(radius)
       .extrude(height)
       .translate((0, 0, z_translation)))

# Subtract the second cylinder from the first to form a crescent shape
crescent = cyl1 - cyl2

# Translate the resulting shape by half the width in the negative Y direction to center it
final_shape = crescent.translate((0, -height/2, 0))

# Save the resulting shape as an STL file
final_shape.val().exportStl("CoT_RS.stl")