import cadquery as cq

# Step 1: Define main prism dimensions
length = 0.75
width = 0.28043
height = 0.02045

# Step 2: Define cut-out dimensions
cutout_length = 0.318403
cutout_width = 0.157741
cutout_height = height  # matches main height

# Step 3: Build the main base prism (centered at (0, 0, 0))
base = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Step 4: Compute cut-out center position
# Center along X (same as base),
# Y: base is centered at 0, so offset by 0.021963 upwards
cutout_center_x = 0
cutout_center_y = 0 + 0.021963
cutout_center_z = 0  # aligned with bottom face of base (since base is at z=0)

# Step 5: Create cut-out box at specified position
cutout = (
    cq.Workplane("XY")
    .transformed(offset=(cutout_center_x, cutout_center_y, cutout_center_z))
    .box(cutout_length, cutout_width, cutout_height, centered=(True, True, False))
)

# Step 6: Subtract cut-out from base
part = base.cut(cutout)

# Step 7: Rotate the part by -90 deg about x-axis (to match orientation)
part = part.rotate((0, 0, 0), (1, 0, 0), -90)

# Step 8: Center the part's center of mass at (0, 0, 0)
# Compute center of mass
com = part.val().Center()
part = part.translate((-com.x, -com.y, -com.z))

# Export to STL
part.val().exportStl("Const.stl")