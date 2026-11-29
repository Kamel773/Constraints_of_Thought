import cadquery as cq

# Dimensions
rect_length = 0.525     # X (long)
rect_width = 0.75       # Y (extrude direction)
rect_height = 0.1125    # Z
trap_long_base = rect_length      # 0.525
trap_short_base = 0.3
trap_height = rect_height         # 0.1125
trap_extrude = rect_width         # 0.75

# Step 1: Create the bottom rectangular block
rect_block = cq.Workplane('XY').box(rect_length, rect_width, rect_height)

# Step 2: Create the trapezium profile (isosceles)
# We will sketch the trapezoid on the YZ plane (for extrusion along Y)
# Place the longer base at the top (aligned with the top face of the rectangle)
# and the shorter base touching one long edge of the rectangle

# Calculate the coordinates of the trapezium in the YZ plane
# We'll place the shorter base at Z = -rect_height/2 (bottom of block)
# and the longer base at Z = +rect_height/2 (top of block), both centered along Y

y0 = -trap_short_base/2     # Start of short base

y1 = trap_short_base/2

y2 = trap_long_base/2

y3 = -trap_long_base/2

z0 = -rect_height/2         # bottom of block
z1 = rect_height/2          # top of block

# Trapezium points (Y, Z):
# 1: (y0, z0)  (short base, left)
# 2: (y1, z0)  (short base, right)
# 3: (y2, z1)  (long base, right)
# 4: (y3, z1)  (long base, left)

trapezium_profile = [
    (y0, z0),
    (y1, z0),
    (y2, z1),
    (y3, z1)
]

# Step 3: Position the trapezium so its short base is flush with one long edge of the rectangle block
# The rectangle is centered at (0,0,0), so its long edge is at X = ±rect_length/2
# We'll place the trapezium at X = rect_length/2 (right edge)

# Create the trapezium sketch and extrude it along X (width = rect_width)
trap_solid = (
    cq.Workplane('YZ')
      .polyline(trapezium_profile)
      .close()
      .extrude(rect_width)
      .translate((rect_length/2, 0, 0))  # shift in +X to align short base with rectangle's right edge
)

# Step 4: Combine the block and trapezium
result = rect_block.union(trap_solid)

# Step 5: Export as STL
result.val().exportStl("CoT.stl")