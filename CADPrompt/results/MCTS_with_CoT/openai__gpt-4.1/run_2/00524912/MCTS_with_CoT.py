import cadquery as cq
# Larger rectangle (door)
door_length = 0.416808
door_width = 0.033235
door_height = 0.75
# Smaller rectangle (hinge)
hinge_length = 0.211685
hinge_width = 0.065736
hinge_height = 0.411987
# Padding from base
padding = 0.0065309
# Create the door (larger rectangle)
door = (
    cq.Workplane("XY")
    .rect(door_length, door_width)
    .extrude(door_height)
)
# The door is centered at origin; its bottom face is at z=0, top at z=door_height
# Create the hinge profile in the YZ plane, centered at origin
hinge_profile = cq.Workplane("YZ").rect(hinge_length, hinge_width)
# Extrude the hinge in the X direction (to 'thickness' of hinge_height)
hinge = hinge_profile.extrude(hinge_height)
# Now, orient and position the hinge:
# - It is in YZ plane (so extrusion is along X)
# - We want its face flush with the door's edge (door's -X edge),
#   and place its bottom face with a padding from the base of the door
# The hinge is centered at (0,0,0), extends from -hinge_height/2 to +hinge_height/2 in X
# Door is centered at (0,0,0), width along Y, thickness along X
# Place the hinge so that its X=-hinge_height/2 face is flush with door's -X edge
# Door's -X edge: -door_length/2
# So, hinge X translation: -door_length/2 + hinge_height/2
hinge_x = -door_length/2 + hinge_height/2
# Door's bottom: z=0. Place hinge's bottom face at z=padding
# Hinge extends from -hinge_length/2 to +hinge_length/2 in Z
# So, to place hinge's bottom at z=padding, move hinge up in Z by (hinge_length/2 + padding)
hinge_z = hinge_length/2 + padding
# No translation needed in Y (centered)
hinge = hinge.translate((hinge_x, 0, hinge_z))
# Combine door and hinge
result = door.union(hinge)
result.val().exportStl("MCTS_with_CoT.stl")