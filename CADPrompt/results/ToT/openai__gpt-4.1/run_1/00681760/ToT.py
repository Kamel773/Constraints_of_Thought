import cadquery as cq

# Dimensions
rect_length = 0.525       # X-axis
rect_width = 0.75         # Y-axis
rect_height = 0.1125      # Z-axis
trap_long_base = rect_length
trap_short_base = 0.3
trap_height = rect_height # Along Z
extrude_depth = rect_width

# Create the base rectangle block
base = cq.Workplane('XY').box(rect_length, rect_width, rect_height, centered=(True, True, False))

# Calculate the offset for the trapezium sketch so its small base aligns with one long edge of the rectangle block
# The rectangle is centered at (0, 0, 0), with its bottom at z=0
# The trapezium's small base must sit on the top face of the rectangle at one long edge
# The top face of the rectangle is at z=rect_height

# The large base of the trapezium (trap_long_base) must be co-linear with the rectangle's long edge
# The small base is 0.3, so the trapezium must be offset so that its short base aligns with one long edge of the rectangle

# Let's put the small base along the negative X edge of the rectangle at z=rect_height
# Trapezium will be extruded along the Y axis, so we draw it on the XZ plane at y = -rect_width/2

# Coordinates for the trapezium on the XZ plane:
# Small base centered on (-rect_length/2, z=rect_height)
# Vertices (from left to right):
# 1. (-(rect_length/2), 0)               # bottom left (long base)
# 2. ( (rect_length/2), 0)               # bottom right (long base)
# 3. ( (trap_short_base/2), trap_height) # top right (short base)
# 4. (-(trap_short_base/2), trap_height) # top left (short base)

trapezium_profile = (
    cq.Workplane('XZ', origin=(-rect_length/2, -rect_width/2, rect_height))
    .moveTo(0, 0)
    .lineTo(rect_length, 0)
    .lineTo(rect_length - (rect_length - trap_short_base)/2, trap_height)
    .lineTo((rect_length - trap_short_base)/2, trap_height)
    .close()
)

# Extrude the trapezium along Y axis (i.e., width direction)
trapezium_solid = trapezium_profile.extrude(rect_width)

# The position is set so that the small base is flush with the negative X edge and sits on top of the rectangle block
# Now combine both solids
result = base.union(trapezium_solid)

# Export to STL
result.val().exportStl("ToT.stl")