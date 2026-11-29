from cadquery import cq

cq = cq

# Step 1: Create a cylinder with specified height and radius
cylinder = cq.Workplane("XY").circle(0.75).extrude(0.48649)

# Step 2: Define the central circular cutout with specified diameter
cutout_diameter = 0.243243243243244
cutout_radius = cutout_diameter / 2
cutout = cq.Workplane("XY").circle(cutout_radius).extrude(0.48649)

# Step 3 & 4: Position the cutout at the center of the cylinder and extend it through the entire height
cutout = cutout

# Step 5: Perform the subtraction of the cutout from the cylinder
result = cylinder - cutout

# Export the result as an STL file
result.val().exportStl("Const.stl")