from cadquery import cq

# Create a cylinder with specified dimensions
result = cq.Workplane("XY").circle(0.75).extrude(0.375)

# Define the small circular cutout dimensions
cutout_diameter = 0.237219 / 2

# Position the cutout at the center of the cylinder and perform the circular cutout
result = result.faces("<Z").hole(cutout_diameter)

# Save the result as an STL file
result.val().exportStl("Const.stl")