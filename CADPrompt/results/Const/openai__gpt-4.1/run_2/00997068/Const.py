import cadquery as cq

# Step 1: Define dimensions
length = 0.650       # X direction (short, as per description)
width = 0.74801      # Y direction
height = 0.03125     # Z direction (extrusion height)

# Step 3: Define cutout dimensions
cutout_width = 0.1625
cutout_height = 0.0125

# Step 4: Cutout offset from the left edge and bottom
cutout_left_offset = 0.01875
cutout_bottom_offset = 0.0

# (For clarity, assign the Z position of the cutout at base)
cutout_z_pos = 0.0  # cutout is on the bottom face

# Step 1 & 2: Create the base plate
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 5: Check cutout width is ~1/4 original length
assert abs(cutout_width - (length / 4)) < 0.01 * length, "Cutout width must be approximately 1/4th the base length."

# Step 4: Position cutout on the bottom face, offset from left edge
# The base is centered on (0,0), so we need to compute the correct X and Y for the cutout's center.
base_min_x = -length / 2
base_min_y = -width / 2

cutout_center_x = base_min_x + cutout_left_offset + cutout_width / 2
cutout_center_y = base_min_y + cutout_bottom_offset + cutout_height / 2

# Step 6: Create the cutout as a box, then cut it from the base
cutout = (
    cq.Workplane("XY")
    .workplane(offset=cutout_z_pos)
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_width, cutout_height)
    .extrude(height)
)

# Subtract the cutout from the base
final = base.cut(cutout)

# Export the result
final.val().exportStl("Const.stl")