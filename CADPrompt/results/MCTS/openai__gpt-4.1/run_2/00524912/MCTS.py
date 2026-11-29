import cadquery as cq

# Dimensions
# Door panel (large rectangle)
door_length = 0.416808  # X direction
door_width = 0.033235   # Y direction
door_height = 0.75      # Z direction

# Hinge (small rectangle)
hinge_length = 0.211685   # X' direction (will be aligned after rotation)
hinge_width = 0.065736    # Y' direction
hinge_height = 0.411987   # Extrusion direction

# Padding from the base of the door panel
hinge_padding = 0.0065309

# 1. Create the door panel (large rectangle)
door = (
    cq.Workplane("XY")
    .rect(door_length, door_width)
    .extrude(door_height)
)

# 2. Create the hinge (small rectangle)
# Centered at the same point as door, in YZ plane
# To do this, start at the origin in the YZ plane, sketch, extrude along X, then rotate and move
# But after rotation, the hinge's length will be along Y, width along X
hinge = (
    cq.Workplane("YZ")
    .rect(hinge_length, hinge_width)
    .extrude(hinge_height)
)

# The hinge is centered at the same point as the door panel.
# After extrusion, the hinge extends in the positive X direction from the YZ plane at X=0.
# To attach the hinge to the door panel:
#   - The hinge should be perpendicular to the door (in the YZ plane), connected at one edge (the 'height' or Z=0 face) with a padding from the base.
#   - The hinge extrusion direction is along X, so after extruding, it needs to be moved and rotated.
# The hinge's X size after extrusion is 'hinge_height'.

# Let's rotate the hinge so that its extrusion goes along Z (like the door's height), and width is along Y, length is along X.
# But the spec says: "rotated 90 degrees around the Z-axis" (so after extrusion along X, rotate 90 deg about Z)

hinge_rotated = (
    hinge
    .rotate((0,0,0), (0,0,1), 90)
)

# Now, position the hinge so its bottom edge is at Z = hinge_padding, and its side is flush with the door's edge.
# The hinge is centered at the origin. The door is also centered at the origin.
# The door's height runs 0 to door_height in Z (since extrude, using default direction).
# The hinge's Z extent is from -hinge_length/2 to hinge_length/2 (after rotation),
# Y extent is -hinge_width/2 to +hinge_width/2, X extent is 0 to hinge_height.
# After rotation, the hinge's X and Y are swapped.
# After rotation 90 deg about Z, the hinge's extrusion (which was X) is now along Y.
# So, after rotation:
#   - X: -hinge_width/2 to +hinge_width/2
#   - Y: 0 to hinge_height
#   - Z: -hinge_length/2 to +hinge_length/2

# The door's Y extent is -door_width/2 to +door_width/2
# Position the hinge so its Y=0 face aligns with the door's Y = -door_width/2 (i.e., attached to the 'left' edge)

# For Z, the bottom of the hinge should be at hinge_padding above Z=0 of the door. So move it by (hinge_length/2 + hinge_padding) in Z from the door's base (since its center is at Z=0).
# For X, align centers (both are centered at X=0).

# Compute translation values:
hinge_translate_x = 0  # same center as door
hinge_translate_y = -door_width/2  # align hinge's Y=0 face to door's Y=-door_width/2
hinge_translate_z = (hinge_length/2) + hinge_padding - (door_height/2)  # move up from the door's center

hinge_positioned = hinge_rotated.translate((hinge_translate_x, hinge_translate_y, hinge_translate_z))

# Combine the door and the hinge
assembly = door.union(hinge_positioned)

# Export as STL
assembly.val().exportStl("MCTS.stl")