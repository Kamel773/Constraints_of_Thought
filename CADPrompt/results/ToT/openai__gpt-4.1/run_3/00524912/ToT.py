import cadquery as cq

# Dimensions for the larger rectangle (door)
door_len = 0.416808
door_wid = 0.033235
door_ht = 0.75

# Dimensions for the smaller rectangle (hinge)
hinge_len = 0.211685
hinge_wid = 0.065736
hinge_ht = 0.411987

# Padding from the base of the door to the hinge
hinge_pad = 0.0065309

# Create the door (larger rectangle) in the X-Y plane, extruded in Z
door = (
    cq.Workplane("XY")
    .rect(door_len, door_wid)
    .extrude(door_ht)
)

# To attach the hinge (smaller rectangle) to the door's edge, we need to:
# - Center it on the same origin
# - Rotate it 90 degrees around the Z axis
# - Move it to one edge in X, and pad it up from the base in Z
#
# The hinge sits perpendicular (in the Y-Z plane), so after rotation, its length runs along Y and width along X.
# We want the hinge's width to just touch or slightly intersect the door's side (for a hinge effect).

# Find the X position for the hinge: it should be at the edge of the door.
door_edge_x = door_len / 2
hinge_center_x = door_edge_x + hinge_wid / 2  # Because after rotation, hinge width runs along X

# Z position: hinge's base is hinge_pad above the door's base
hinge_center_z = hinge_pad + hinge_ht / 2

# Y position: center it with the door
door_center_y = 0.0

# Create the hinge (smaller rectangle), rotated and placed
hinge = (
    cq.Workplane("XY")
    .rect(hinge_wid, hinge_len)  # After rotation, width is along X, length along Y
    .extrude(hinge_ht)
    .rotate((0, 0, 0), (0, 0, 1), 90)  # Rotate 90 degrees around Z
    .translate((hinge_center_x, door_center_y, hinge_center_z))
)

# Combine door and hinge
assembly = door.union(hinge)

# Export as STL
assembly.val().exportStl("ToT.stl")