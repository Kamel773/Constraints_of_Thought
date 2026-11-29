import cadquery as cq

# Dimensions
# Large rectangle (door)
length_large = 0.416808  # along X
width_large = 0.033235  # along Y
height_large = 0.75     # along Z

# Small rectangle (hinge)
length_small = 0.211685  # along its local X (will become Y after rotation)
width_small = 0.065736   # along its local Y (will become X after rotation)
height_small = 0.411987  # along Z

# Padding from base of large rectangle to base of small rectangle
padding = 0.0065309

# Create the large rectangle (door) in X-Y plane, extruded along Z
large_rect = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(length_large, width_large)
    .extrude(height_large)
)

# Calculate connection point for the hinge
# We want the hinge to be connected along the long edge of the door (let's use the +X edge),
# and centered vertically, with a small gap from the base

# Positioning for hinge:
# The center of the hinge should be:
# X: at (length_large/2 + width_small/2), so it sits flush with the door's +X face
# Y: 0 (centered relative to door)
# Z: (height_small/2 + padding), so its bottom is 'padding' above the base

# Create the small rectangle (hinge) in its reference frame
small_rect = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(length_small, width_small)
    .extrude(height_small)
)

# Rotate the hinge 90 deg about Z to put it in the Y-Z plane
# After rotation, the hinge's length runs along Y, width along X
small_rect_rot = (
    small_rect.rotate((0, 0, 0), (0, 0, 1), 90)
)

# Now translate to hinge position relative to the door
hinge_pos_x = length_large/2 + width_small/2  # move along +X to touch the edge
hinge_pos_y = 0                              # centered in Y
hinge_pos_z = height_small/2 + padding       # offset above base
small_rect_final = (
    small_rect_rot.translate((hinge_pos_x, hinge_pos_y, hinge_pos_z))
)

# Combine both parts
assembly = large_rect.union(small_rect_final)

# Export as STL
assembly.val().exportStl("CoT.stl")
