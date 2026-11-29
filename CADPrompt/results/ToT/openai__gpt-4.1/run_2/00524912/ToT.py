import cadquery as cq

# Dimensions for the door (larger rectangle)
door_length = 0.416808  # X-axis
door_width = 0.033235   # Y-axis
door_height = 0.75      # Z extrusion

# Dimensions for the hinge (smaller rectangle)
hinge_length = 0.211685  # X (after rotation becomes Y)
hinge_width = 0.065736   # Y (after rotation becomes X)
hinge_height = 0.411987  # Z extrusion

# Padding from the base of the door to the bottom of the hinge
padding = 0.0065309

# Create the door in the X-Y plane, extruded along Z
door = (
    cq.Workplane("XY")
    .rect(door_length, door_width)
    .extrude(door_height)
)

# Center of the door
# Since the door is at (0,0), its center is at (0,0), bottom at Z=0

# The hinge is to be positioned in the Y-Z plane, centered at the same point as the door,
# rotated 90 deg around Z, and connected at one edge with the specified padding.
# After rotation, the hinge's X and Y swap, so:
#   - length (X before rotation) becomes along Y
#   - width (Y before rotation) becomes along -X
# We'll rotate around Z by 90 degrees, so its face is in the Y-Z plane.

# Calculate the translation for the hinge:
# - The door's right edge in X: door_length / 2
# - After rotation, the hinge extends along -X from its center by hinge_width/2
#   so to connect the left edge of the hinge to the right edge of the door:
#   move the hinge center to (door_length/2 + hinge_width/2, ...)
# - In Z, the hinge's bottom should be at (padding) above the door's base:
#   so hinge center in Z is (hinge_height/2 + padding)

hinge_center_x = door_length/2 + hinge_width/2
hinge_center_y = 0  # Centered same as door
hinge_center_z = hinge_height/2 + padding

hinge = (
    cq.Workplane("XY")
    .rect(hinge_length, hinge_width)
    .extrude(hinge_height)
    .rotate((0,0,0), (0,0,1), 90) # Rotate 90 deg about Z
    .translate((hinge_center_x, hinge_center_y, hinge_center_z))
)

# Combine door and hinge
assembly = door.union(hinge)

# Export as STL
assembly.val().exportStl("ToT.stl")