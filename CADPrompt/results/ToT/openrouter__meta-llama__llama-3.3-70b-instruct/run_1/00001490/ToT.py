from cadquery import cq

cq = cq
# Create a workplane at the origin
workplane = cq.Workplane("XY")
# Create a cylinder with a height of 0.48649 units and a radius of 0.75 units
result = workplane.cylinder(0.48649, 0.75)
# Create a central circular cutout with a diameter of 0.243243243243244 units that extends through the entire height of the cylinder
result = result.faces("<Z").hole(0.121621621621622)
# Save the output with .val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")