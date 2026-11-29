import cadquery as cq

# Dimensions
rect_length = 0.75   # Long edge
rect_width  = 0.0625 # Short edge
rect_height = 0.0034 # Thickness

# Step 1: Create the 'floor' plate (XY plane)
floor = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Step 2: Create the 'wall' plate (will be oriented in YZ plane)
# We build it in the XY plane for simplicity and then rotate/translate.
wall = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Step 3: Position and orient the 'wall' plate
# Goal: Make the long edge (length) of the wall coincide with the long edge of the floor, forming a right angle.
# The 'wall' must stand upright at one long edge of the 'floor'.
# - Rotate 'wall' 90 deg about X so it is in the YZ plane.
# - Move it so its bottom long edge is coincident with the top face of the 'floor', sharing the Y axis.

# The XY origin for both plates is at their center, so we need to shift the 'wall' by:
# -X: 0 (no movement)
# -Y: 0 (aligned)
# -Z: Up by half its height, and shift in X so the edge aligns with the 'floor' long edge.

# First, rotate wall 90 deg about X axis
wall = wall.rotate((0,0,0), (1,0,0), 90)

# Now, move wall so its bottom long edge (length) sits on top of the floor's top face, aligned at the long edge.
# The floor's top face is at +rect_height/2 in Z (since center at 0), so top Z = rect_height/2
# The wall's bottom edge after rotation is at -rect_width/2 in Z (since width is now Z)
# To bring its bottom up to floor's top:
wall_z_shift = (rect_height/2) + (rect_width/2)

# The wall's center is at (0,0,0) after rotation. To put its long edge flush with the floor's long edge,
# shift along X by half the sum of both thicknesses (the plates' thickness is rect_height), so their sides are flush
# Actually, since both are centered, and the wall should be flush with the edge of the floor in X direction (along the LENGTH),
# the wall's center remains at X=0, and the rectangle extends from -rect_length/2 to +rect_length/2 in X.
# The bottom long edge of both plates is at Y=-rect_width/2. So their centers align in X and Y.
# No further X or Y translation is required.

wall = wall.translate((0, 0, wall_z_shift))

# Step 4: Combine the two solids
total = floor.union(wall)

# Export as STL
total.val().exportStl("Const.stl")