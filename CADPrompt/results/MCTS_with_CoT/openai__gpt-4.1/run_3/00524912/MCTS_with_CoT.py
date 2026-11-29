import cadquery as cq

# Larger rectangle (door)
door_length = 0.416808
door_width = 0.033235
door_height = 0.75

door = (
    cq.Workplane("XY")
    .rect(door_length, door_width)
    .extrude(door_height)
)

# Smaller rectangle (hinge)
hinge_length = 0.211685
hinge_width = 0.065736
hinge_height = 0.411987
padding = 0.0065309

# Center positions for alignment
# Door is centered at (0,0,door_height/2)
# Hinge is to be centered with the door, but attached to one edge, with padding from base

# The hinge is in the YZ plane, so first create in XY, then rotate
hinge = (
    cq.Workplane("XY")
    .rect(hinge_length, hinge_width)
    .extrude(hinge_height)
)

# Rotate hinge 90 deg about Z so it lies in the YZ plane
hinge = hinge.rotate((0,0,0), (0,0,1), 90)

# Calculate translation:
# The hinge should be centered along the Y axis with the door,
# and placed so its (now X) min face is flush with the door's side at x = -(door_length/2)
# Since the hinge is thicker than the door, we want the hinge's face at x = -(door_length/2) (left edge of door)
# The hinge's min X face is at -(hinge_width/2) after rotation
# Translation along X: move so that -(hinge_width/2) aligns with -(door_length/2)
# Translation along Z: pad above the base by 'padding' units
# So hinge's min Z is at padding, so center is at (hinge_height/2 + padding)

hinge = hinge.translate((-(door_length/2)+(hinge_width/2), 0, (hinge_height/2)+padding))

# Move the door up so its base is at Z=0
# By default, door is extruded in +Z direction from Z=0, so its base is already at Z=0
# Combine both solids
result = door.union(hinge)

result.val().exportStl("MCTS_with_CoT.stl")