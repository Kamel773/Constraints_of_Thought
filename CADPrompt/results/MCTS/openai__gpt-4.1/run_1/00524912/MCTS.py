import cadquery as cq

# Dimensions for the larger rectangle (door)
door_length = 0.416808    # X direction
door_width = 0.033235     # Y direction
door_height = 0.75        # Z direction

# Dimensions for the smaller rectangle (hinge)
hinge_length = 0.211685   # Along X (before rotation)
hinge_width = 0.065736    # Along Y (before rotation)
hinge_height = 0.411987   # Extrude along Z
hinge_padding = 0.0065309 # Padding from the base of the door

# 1. Create the door
result = (
    cq.Workplane("XY")
      .rect(door_length, door_width)
      .extrude(door_height)
)

# 2. Create the hinge rectangle (on YZ plane, centered at same origin, rotated 90deg around Z)
#    We'll sketch hinge on YZ, extrude along X, then rotate + translate it into place
#    After rotation, the hinge's extrusion aligns with Y, and its faces with X and Z

# The hinge is to be connected to the door at one edge (the long side, as a hinge would be).
# The hinge's length is parallel to the door's height (Z), width is along Y after rotation.

# The hinge must be offset from the base of the door by 'hinge_padding' along Z.
# We'll position the hinge so that its length (hinge_length, along Z) is flush with the door's height, but starts at 'hinge_padding' above the base.

# So, hinge center along Z is:
#   Z_hinge_center = -door_height/2 + hinge_padding + hinge_length/2

# The hinge should be attached to the door's edge along +Y (or -Y), i.e., offset from door center by (door_width + hinge_width)/2 in Y
# We'll attach it to the +Y edge.

hinge_z_center = -door_height/2 + hinge_padding + hinge_length/2
hinge_y_center = (door_width + hinge_width)/2

hinge = (
    cq.Workplane("YZ")
      .center(0, 0)
      .rect(hinge_length, hinge_width)
      .extrude(hinge_height)
      # The above extrudes along X (YZ plane), so hinge_height is along X
      # Now rotate so that hinge_height is along Y (as required by the description: rotated 90 deg about Z)
      .rotate((0,0,0), (0,0,1), 90)
      # Now translate to the correct position
      .translate((0, hinge_y_center, hinge_z_center))
)

# 3. Combine door and hinge
assembly = result.union(hinge)

# Export as STL
assembly.val().exportStl("MCTS.stl")