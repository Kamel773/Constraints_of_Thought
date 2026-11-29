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

# Create the larger rectangle (door) in the XY plane
# Centered at (0, 0, door_height/2)
door = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(door_length, door_width)
    .extrude(door_height)
)

# The hinge must be in the YZ plane, centered at the same point as the larger rectangle
# and offset so that it is connected at one edge with padding from the base.
# First, calculate the base position:
# The hinge should be attached along the long edge of the door (door_length),
# so we align the hinge's "width" to the door's "width", and its "length" along Z.

# The hinge in the YZ plane, extruded along X
# Create hinge profile in YZ, then extrude along X
# We want the hinge's X position to be at one edge of the door (for example, at -door_length/2)
# Center the hinge along the Y axis with respect to the door (since the widths are different)
# The base of the hinge along Z should be at padding above the bottom of the door

# Calculate positions
hinge_x = -door_length/2  # Attach to left edge of door
hinge_y = 0  # Centered in Y
hinge_z = padding + hinge_height/2  # So bottom of hinge is at padding above the door base

door_base_z = 0  # door extrudes from z=0 to z=door_height

# Build the hinge
hinge = (
    cq.Workplane("YZ")
    .center(0, 0)
    .rect(hinge_width, hinge_height)
    .extrude(hinge_length)
    .translate((hinge_x + hinge_length/2, hinge_y, hinge_z))
)

# Fuse the hinge to the door
result = door.union(hinge)

result.val().exportStl("MCTS_with_Const.stl")