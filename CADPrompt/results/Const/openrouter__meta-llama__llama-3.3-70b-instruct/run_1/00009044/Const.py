from cadquery import cq

# Step 1: Create a cylinder with specified dimensions
height = 0.375
radius = 1.5 / 2
cylinder = cq.Workplane("XY").cylinder(radius, height)

# Step 3: Define the small circular cutout dimensions
cutout_diameter = 0.237219
cutout_radius = cutout_diameter / 2

# Step 4 & 5: Position the small circular cutout at the center of the cylinder
cutout = cq.Workplane("XY").circle(cutout_radius).extrude(height)

# Step 6: Perform a subtraction operation to create the cutout
result = cylinder.cut(cutout)

# Export the result as STL file
result.val().exportStl("Const.stl")