import cadquery as cq

# Dimensions for the larger rectangle (door)
door_length = 0.416808  # X-axis
door_width = 0.033235   # Y-axis
door_height = 0.75      # Z-axis

# Dimensions for the smaller rectangle (hinge)
hinge_length = 0.211685   # X-axis before rotation
hinge_width = 0.065736    # Y-axis before rotation
hinge_height = 0.411987   # Z-axis

# Padding from the base of the larger rectangle
door_hinge_padding = 0.0065309

# Step 1 & 2: Create the larger rectangle (door), centered at origin
# (Box is centered by default in CadQuery)
door = (
    cq.Workplane("XY")
    .box(door_length, door_width, door_height, centered=(True, True, True))
)

# Step 3: Create the smaller rectangle (hinge) as a box centered at the origin
# We'll create it in the XY plane, then rotate it to stand in the YZ plane
hinge = (
    cq.Workplane("XY")
    .box(hinge_length, hinge_width, hinge_height, centered=(True, True, True))
)

# Step 4: Rotate the hinge 90 degrees about Z so its plane matches YZ
hinge = hinge.rotate((0, 0, 0), (0, 0, 1), 90)

# Step 5: Align center of hinge to center of door in Y and Z (they're both at origin already)
# Step 6: Compute translation along X to connect the hinge at one edge of the door with padding
# After rotation, hinge dimensions along axes are:
#   X: hinge_width
#   Y: hinge_length
#   Z: hinge_height
#
# The hinge should be positioned so that its minimum X is:
#   min_x(hinge) = min_x(door) + door_width/2 - hinge_width/2 + door_hinge_padding
# Since door is centered at (0,0,0):
#   min_x(door) = -door_length/2
# After rotation, hinge is centered at (0,0,0), so min_x(hinge) = -hinge_width/2
# Set translation_x so:
#   -hinge_width/2 + translation_x = -door_length/2 + door_width/2 - hinge_width/2 + door_hinge_padding
# Thus:
#   translation_x = -door_length/2 + door_width/2 + door_hinge_padding
translation_x = -door_length/2 + door_width/2 + door_hinge_padding

hinge = hinge.translate((translation_x, 0, 0))

# Step 7: Proportionality constraints are satisfied by the given dimensions (see constraints)

# Combine both solids
assembly = door.union(hinge)

# Export to STL
assembly.val().exportStl("Const.stl")