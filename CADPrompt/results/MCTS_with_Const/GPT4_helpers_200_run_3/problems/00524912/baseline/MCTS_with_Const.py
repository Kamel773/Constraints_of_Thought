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
result = cq.Workplane("XY").rect(door_length, door_width).extrude(door_height)

# Calculate hinge position:
# Center of door at (0,0,door_height/2)
# Place hinge in YZ plane, centered at (0,0,0)
# To place hinge so its edge touches the side of the door (along X),
# after rotating 90 deg around Z, the hinge's 'width' is along X, and 'length' is along Y
# The hinge should be translated so its -X face is flush (with padding) to door's -Y edge
# After rotation, the hinge's length is along X (before: along Y), width is along Y (before: along X)
# So after rotation, hinge's width is along Y, hinge's length is along X

# Hinge origin before rotation is (0,0,0)
# We will:
# - create hinge on XY plane at origin
# - rotate 90 deg around Z (so length becomes along Y)
# - translate to attach its edge to the door's -Y edge, with padding above base

# The hinge must be translated to:
# - X: align hinge's -length/2 (after rotation) to door's -Y edge (which is at -door_width/2)
# But after rotation, its 'length' is along Y, 'width' along X
# So hinge's -width/2 (after rotation) is along X
# To connect to the door's -Y edge, we need to move along Y by (-door_width/2 + hinge_width/2)
# But the hinge must touch the door's -Y edge, so center the hinge at Y = -door_width/2 + hinge_width/2
# Vertically, the hinge's base is above the XY plane by hinge_padding
# So Z translation is (hinge_height/2 + hinge_padding)

hinge = (
    cq.Workplane("XY")
    .rect(hinge_length, hinge_width)
    .extrude(hinge_height)
    .rotate((0,0,0),(0,0,1),90)
    .translate((0, -door_width/2 + hinge_width/2, hinge_height/2 + hinge_padding))
)

# Union the hinge with the door
result = result.union(hinge)

result.val().exportStl("MCTS_with_Const.stl")