from cadquery import cq

# Create a cylinder with a height of0.48649 units and a radius of 0.75 units
result = cq.Workplane('XY').circle(0.75).extrude(0.48649)

# Create a central circular cutout with a diameter of 0.243243243243244 units
cutout = cq.Workplane('XY').circle(0.243243243243244/2).extrude(0.48649)

# Subtract the cutout from the cylinder
result = result - cutout

# Save the result as an STL file
result.val().exportStl('CoT_RS.stl')