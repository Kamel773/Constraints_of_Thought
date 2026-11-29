import cadquery as cq

# Dimensions for the larger rectangle (door)
door_length = 0.416808
door_width = 0.033235
door_height = 0.75

# Dimensions for the smaller rectangle (hinge)
hinge_length = 0.211685
hinge_width = 0.065736
hinge_height = 0.411987

# Padding from the base of the larger rectangle
padding = 0.0065309

# Create the larger rectangle (door) in the XY plane, extruded in Z
# Centered at (0, 0, door_height / 2)
door = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(door_length, door_width)
    .extrude(door_height)
)

# The hinge is to be placed in the YZ plane (perpendicular to XY), centered at the same point as the door,
# rotated 90 degrees around Z, and attached at one edge with padding from the door base.

# The door's bounding box in X: -door_length/2 to +door_length/2
# Attach the hinge at the left (minimum X) edge of the door, so that its face is flush with the door's edge.
# The hinge is extruded along X (after rotation), so we want its inner face at x = -door_length/2.
# Since extrusion is symmetric about its center, we need to shift hinge by +hinge_length/2 in X after rotating, so its face sits at x = -door_length/2.
# In Y: center aligned.
# In Z: bottom of hinge at padding above z=0 (door base) -> hinge center at z = padding + hinge_height/2.

# Build the hinge box on YZ (centered at origin), then rotate and translate it appropriately.
hinge = (
    cq.Workplane("YZ")
    .center(0, 0)
    .rect(hinge_width, hinge_height)
    .extrude(hinge_length)
    # After extrusion, local X is hinge_length, local Y is hinge_width, local Z is hinge_height
    .rotate((0,0,0), (0,0,1), 90)  # Rotate 90 deg about Z to orient in YZ plane
    .translate((
        -door_length/2 + hinge_length/2,  # X: so inner face is at door's left edge
        0,                               # Y: center
        padding + hinge_height/2         # Z: padding above door base
    ))
)

# Fuse the hinge to the door
result = door.union(hinge)

result.val().exportStl("MCTS_with_Const.stl")
