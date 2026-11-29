import cadquery as cq

# Dimensions for the 'door' (larger rectangle)
door_length = 0.416808   # along X
door_width = 0.033235    # along Y
door_height = 0.75       # extrude along Z

# Dimensions for the 'hinge' (smaller rectangle)
hinge_length = 0.211685    # along X before rotation
hinge_width = 0.065736     # along Y before rotation
hinge_height = 0.411987    # extrude along Z after rotation

# Padding from base of larger rectangle
padding = 0.0065309

# Create the door (larger rectangle) in X-Y plane, base at Z=0
door = (
    cq.Workplane("XY")
    .rect(door_length, door_width)
    .extrude(door_height)
)

# The center of the door is at (0, 0, door_height/2)
# The hinge should be in the Y-Z plane, centered at (0, 0, 0), rotated 90 deg around Z
# After rotation, hinge's length (now Y) should align with Z of door, and hinge's width (now X) should extend along X
# We want hinge's face to be flush to one edge of the door (say, at X = -door_length/2), and offset from the base by 'padding'

# Create hinge profile in X-Y, then extrude along Z (will become Y after rotation)
hinge = (
    cq.Workplane("XY")
    .rect(hinge_length, hinge_width)
    .extrude(hinge_height)
    # Center is at (0,0, hinge_height/2)
    # Rotate 90 deg about Z to put in Y-Z plane
    .rotate((0, 0, 0), (0, 0, 1), 90)
    # Move so that its face is flush to left edge of door (X = -door_length/2), and bottom edge is at Z = padding
    # After rotation, hinge_length runs along Y, hinge_width runs along X
    # To align hinge's right face (after rotation) at X = -door_length/2:
    .translate((-(door_length/2) - (hinge_width/2), 0, (hinge_height/2) + padding))
)

# Combine the door and hinge
assembly = door.union(hinge)

# Export to STL
assembly.val().exportStl("CoT_RS.stl")