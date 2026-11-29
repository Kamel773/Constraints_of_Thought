import cadquery as cq

# Dimensions for the larger rectangle (the 'door')
door_length = 0.416808   # along X
door_width = 0.033235    # along Y
door_height = 0.75       # extrude along Z

# Dimensions for the smaller rectangle (the 'hinge')
hinge_length = 0.211685  # will align with Y after rotation
hinge_width = 0.065736   # will align with X after rotation
hinge_height = 0.411987  # extrude along Z

# Padding from the base of the door for hinge placement
hinge_padding = 0.0065309

# Create the door in the X-Y plane, extruded in Z
door = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(door_length, door_width)
    .extrude(door_height)
)

# The hinge starts in the X-Y plane, but needs to be in the Y-Z plane and rotated 90 deg around Z
# So, we create it centered at the origin, extrude along Z, then rotate and translate
# After rotation, hinge_length aligns with Y-axis, hinge_width with X-axis

# The hinge should be centered at the same point as the door, but shifted so its base aligns
# with the door's side (along the +X edge), and sits with a padding above the door's base
# The hinge should be connected to the +X long edge of the door

# Calculate translation:
# After rotation, the hinge's width (hinge_width) extends along Y, and hinge's length (hinge_length) extends along X
# To be connected at the +X edge of the door:
# X shift: (door_length / 2) + (hinge_length / 2)
# Y shift: 0
# Z shift: (hinge_height / 2) + hinge_padding

hinge = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(hinge_length, hinge_width)
    .extrude(hinge_height)
    # rotate 90 degrees around Z so hinge_length becomes Y, hinge_width becomes X
    .rotate((0, 0, 0), (0, 0, 1), 90)
    # translate to connect to door's +X edge, sitting above the base with padding
    .translate(( (door_length/2) + (hinge_length/2), 0, (hinge_height/2) + hinge_padding ))
)

# Combine the two solids
result = door.union(hinge)

# Export as STL
result.val().exportStl("CoT_RS.stl")