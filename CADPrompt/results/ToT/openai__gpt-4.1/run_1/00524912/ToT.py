import cadquery as cq

# Parameters for the larger rectangle (the 'door')
door_length = 0.416808
door_width = 0.033235
door_height = 0.75

# Parameters for the smaller rectangle (the 'hinge')
hinge_length = 0.211685
hinge_width = 0.065736
hinge_height = 0.411987

# Padding from the base of the door
hinge_padding = 0.0065309

# Build the door in the X-Y plane (centered at origin)
door = (
    cq.Workplane("XY")
    .rect(door_length, door_width)
    .extrude(door_height)
)

# The center of the door is at (0, 0, door_height/2)
# The hinge should be centered at the same X (0), but in the Y-Z plane
# After a 90 deg rotation around Z, its local X becomes world Y, and its local Y becomes world -X
# So, create hinge in XY, rotate, then translate so its edge meets the door's edge

# The hinge is to be connected to the door at one long edge, with a padding from the bottom
# The hinge's center after rotation will be offset from the door's center by:
# X: (door_length/2) + (hinge_width/2)   (since hinge is sticking out from door's long edge)
# Y: 0
# Z: -door_height/2 + hinge_padding + hinge_height/2

hinge = (
    cq.Workplane("XY")
    .rect(hinge_length, hinge_width)
    .extrude(hinge_height)
    .rotate((0,0,0), (0,0,1), 90)
    .translate(( (door_length/2) + (hinge_width/2), 0, -door_height/2 + hinge_padding + (hinge_height/2) ))
)

# Combine door and hinge
assembly = door.union(hinge)

# Export the result
assembly.val().exportStl("ToT.stl")