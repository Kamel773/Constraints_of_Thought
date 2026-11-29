import cadquery as cq

# Dimensions for the larger rectangle (door)
door_length = 0.416808  # X-axis (length)
door_width = 0.033235   # Y-axis (width)
door_height = 0.75      # Z-axis (extrude height)

door = (
    cq.Workplane("XY")
    .rect(door_length, door_width)
    .extrude(door_height)
)

# Dimensions for the smaller rectangle (hinge)
hinge_length = 0.211685   # X-axis (before rotation)
hinge_width = 0.065736    # Y-axis (before rotation)
hinge_height = 0.411987   # Z-axis (extrude height)
padding = 0.0065309       # Padding from base of the door

# The hinge is to be in the YZ plane, centered to the door, and rotated 90deg about Z.
# We'll first create it in the XY plane, then rotate and position it.

# Center of door in X-Y at (0,0), door base at Z=0
# After rotation, hinge's center is at (0,0,0). We must move it so its edge aligns with the door edge, and is padded from the base.

# After rotation (90deg about Z):
#   - Hinge's length runs along Y
#   - Hinge's width runs along -X
# We want the hinge's -X face to touch the door's +X face, so we shift it by (door_length/2 + hinge_width/2) in X.
# To give it a padding from the door base, we shift it up along Z by (hinge_height/2 + padding).

hinge = (
    cq.Workplane("XY")
    .rect(hinge_length, hinge_width)
    .extrude(hinge_height)
    .translate((0, 0, hinge_height/2))
    .rotate((0,0,0), (0,0,1), 90)  # Rotate 90deg about Z
    .translate((door_length/2 + hinge_width/2, 0, padding + hinge_height/2))
)

# Combine the door and hinge
assembly = door.union(hinge)

# Export to STL
assembly.val().exportStl("CoT_RS.stl")