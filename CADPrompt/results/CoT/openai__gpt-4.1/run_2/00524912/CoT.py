import cadquery as cq

# Dimensions for the larger rectangle (door)
door_length = 0.416808    # X direction
door_width = 0.033235     # Y direction
door_height = 0.75        # Z direction

# Dimensions for the smaller rectangle (hinge)
hinge_length = 0.211685   # X direction (before rotation)
hinge_width = 0.065736    # Y direction (before rotation)
hinge_height = 0.411987   # Z direction

# Padding from the base of the door for hinge placement
padding = 0.0065309

# Step 1: Create the door in the X-Y plane, extruded along Z
door = (
    cq.Workplane("XY")
    .rect(door_length, door_width)
    .extrude(door_height)
)

# Step 2: Create the hinge in the Y-Z plane (we'll rotate it later)
hinge = (
    cq.Workplane("XY")
    .rect(hinge_length, hinge_width)
    .extrude(hinge_height)
)

# Step 3: Position the hinge:
# - Rotate hinge 90 degrees about Z so its 'length' is along Y and 'width' is along X
# - Center hinge at the same XY as the door
# - Move hinge so that its -Z face is at 'padding' above the base of the door
# - Move hinge so that its edge (originally at -hinge_width/2 in X) is flush with the door's edge at -door_width/2 in Y (after rotation)

# After rotation, the hinge's 'length' is along Y, 'width' along X
# To connect at the edge of the door: align hinge's -hinge_width/2 (now in X) with door's -door_width/2 (in Y)

# Compute translation in Y to align the hinge at the door's edge
# Door center is at Y=0, its edge is at Y=-door_width/2
# Hinge (after rotation) is centered at Y=0, so to align its edge to door's edge, move by:
hinge_to_door_y = -door_width/2 + hinge_length/2  # since after rotation, hinge_length is along Y

# Compute translation in X to center hinge with door (both are centered at X=0)
hinge_to_door_x = 0

# Compute translation in Z so the hinge is 'padding' above the base of the door
hinge_to_door_z = padding + hinge_height / 2

# Apply transformations to the hinge
hinge = (
    hinge
    .rotate((0,0,0), (0,0,1), 90)  # Rotate 90 degrees about Z
    .translate((hinge_to_door_x, hinge_to_door_y, hinge_to_door_z))
)

# Combine door and hinge
assembly = door.union(hinge)

# Export to STL
assembly.val().exportStl("CoT.stl")