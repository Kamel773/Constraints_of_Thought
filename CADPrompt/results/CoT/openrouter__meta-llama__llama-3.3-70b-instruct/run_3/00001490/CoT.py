from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").circle(0.75).extrude(0.48649)

# Create a central circular cutout
cutout = cq.Workplane("XY").circle(0.243243243243244 / 2).extrude(0.48649)

# Subtract the cutout from the cylinder
result = result.cut(cutout)

# Save the result as an STL file
result.val().exportStl("CoT.stl")