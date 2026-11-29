import cadquery as cq

# Step 1: Define parameters
cylinder_height = 1.5
cylinder_diameter = 0.6
cylinder_radius = cylinder_diameter / 2

cutout_length = 0.235  # along X (front-to-back, about 1/4 diameter)
cutout_width = cylinder_diameter  # along Y (left-to-right)
cutout_height = 0.292  # along Z (about 1/5 cylinder height)

# Step 2: Create the base cylinder
cylinder = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)

# Step 3: Position the cutout block
# The cutout should be centered in X and Y, and its bottom face should coincide with the top of the cylinder
# That means its base is at (0, 0, cylinder_height), and its top is at (0, 0, cylinder_height + cutout_height)

# In CadQuery, box() is centered on its origin, so to align its bottom to Z=cylinder_height,
# we need to move it up by cylinder_height + cutout_height/2
cutout_center_z = cylinder_height + cutout_height / 2
cutout = (
    cq.Workplane("XY")
    .box(cutout_length, cutout_width, cutout_height)
    .translate((0, 0, cutout_center_z))
)

# Step 4: Subtract the cutout from the cylinder
result = cylinder.cut(cutout)

# Export the result
result.val().exportStl("Const.stl")