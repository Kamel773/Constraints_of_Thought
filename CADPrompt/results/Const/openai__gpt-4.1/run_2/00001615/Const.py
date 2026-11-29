import cadquery as cq

# Step 1: Define main cylinder dimensions
cylinder_height = 1.5
cylinder_diameter = 0.6
cylinder_radius = cylinder_diameter / 2

# Step 2: Define rectangular cutout dimensions
cutout_length = 0.235      # along x-axis
cutout_width = cylinder_diameter  # along y-axis
cutout_height = 0.292      # along z-axis

# Step 3 & 4: Position the rectangular cutout
# The cutout should be centered in x and y relative to the cylinder,
# with its top face flush with the cylinder's top face.
# The cylinder is created on the XY plane centered at (0,0,0), extending +z

# The bottom face of the cutout is at (cylinder_height - cutout_height)
cutout_z = cylinder_height - cutout_height/2  # center of cutout block in z

# Centered in x and y (since width == diameter, it covers the cylinder in y)
cutout_x = 0.0  # center
cutout_y = 0.0  # center

# Step 1: Create the main cylinder
result = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)

# Step 3-4: Create the cutout block
cutout = (
    cq.Workplane("XY")
    .box(cutout_length, cutout_width, cutout_height)
    .translate((cutout_x, cutout_y, cutout_z))
)

# Step 5: Subtract the cutout from the cylinder
result = result.cut(cutout)

# Export
result.val().exportStl("Const.stl")