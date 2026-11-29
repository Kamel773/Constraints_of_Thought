import cadquery as cq

# Dimensions for larger rectangle (door)
door_length = 0.416808
door_width = 0.033235
door_height = 0.75

# Dimensions for smaller rectangle (hinge)
hinge_length = 0.211685
hinge_width = 0.065736
hinge_height = 0.411987

# Padding from base of door
hinge_padding = 0.0065309

# Create the door (larger rectangle) in the XY plane, extruded along Z
# Centered at (0,0,door_height/2)
door = (
    cq.Workplane("XY")
    .rect(door_length, door_width)
    .extrude(door_height)
)

# Hinge: place in the YZ plane, with its face flush to the -Y edge of the door
# The hinge should be oriented so its largest face is in the YZ plane
# The hinge's length (0.211685) is along Y, width (0.065736) is along Z, extruded along X (hinge_height)
# So we create the hinge in the YZ plane, then extrude along X
# Place hinge so that its -X face is flush with the door's -Y edge, with padding from the door base

# To do this, we need to position the hinge as follows:
# - The hinge is centered at (0, 0, 0) before translation
# - To be flush to the door's -Y edge, hinge's min X = door's min X
# - The hinge's min X is at -hinge_height/2, so translate X by (door_length/2 - hinge_height/2)
# - The hinge's center along Y is at -door_width/2 - hinge_length/2 (so that its inner face is exactly flush to door's -Y edge)
# - The hinge's base (min Z) is at hinge_padding above the base of the door, so center Z at (hinge_width/2 + hinge_padding)

hinge = (
    cq.Workplane("YZ")
    .rect(hinge_length, hinge_width)
    .extrude(hinge_height)
    .translate((door_length/2 - hinge_height/2, -door_width/2 - hinge_length/2, hinge_width/2 + hinge_padding))
)

# Combine the hinge and the door
result = door.union(hinge)

result.val().exportStl("MCTS_with_Const.stl")
