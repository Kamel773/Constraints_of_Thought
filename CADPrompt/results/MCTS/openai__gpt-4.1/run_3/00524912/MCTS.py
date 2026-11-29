import cadquery as cq

# Parameters for the larger rectangle (door)
door_length = 0.416808  # X-axis
door_width = 0.033235   # Y-axis
door_height = 0.75      # Z-axis

# Parameters for the smaller rectangle (hinge)
hinge_length = 0.211685  # approx half of door_length
hinge_width = 0.065736   # approx half of door_width, but slightly wider
hinge_height = 0.411987

# Padding from the base of the door for the hinge
hinge_pad = 0.0065309

# 1. Create the door (large rectangle)
door = (
    cq.Workplane("XY")
    .rect(door_length, door_width)
    .extrude(door_height)
)

# 2. Calculate hinge placement
# Hinge will be in the YZ plane, rotated 90 deg around Z, centered at the door's origin
# We want the hinge to be attached along the X=-(door_length/2) face, and positioned so its bottom is hinge_pad above the base of the door

# The hinge's long dimension (length) should run along Y after rotation, and its width along X
# We translate the hinge so its X=-(door_length/2 + hinge_width/2) (so it is attached at the left edge)
# and its base is at Z=hinge_pad
# Centered in Y as door (origin)

hinge_origin_x = -door_length/2 - hinge_width/2
hinge_origin_y = 0
hinge_origin_z = hinge_pad + hinge_height/2

# 3. Create the hinge (small rectangle in YZ, rotated and translated)
hinge = (
    cq.Workplane("YZ")
    .center(0, 0)
    .rect(hinge_length, hinge_width)
    .extrude(hinge_height)
    .translate((0, 0, hinge_height/2))  # Move so base is at Z=0 in YZ, then we can position
    .rotate((0,0,0), (0,0,1), 90)      # Rotate 90 deg around Z to align with door
    .translate((hinge_origin_x, hinge_origin_y, hinge_origin_z - hinge_height/2))
)

# 4. Combine door and hinge
assembly = door.union(hinge)

# Export the result
assembly.val().exportStl("MCTS.stl")