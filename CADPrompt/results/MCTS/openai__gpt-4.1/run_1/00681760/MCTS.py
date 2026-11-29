import cadquery as cq

# Dimensions
rect_length = 0.525  # along X
rect_width = 0.75    # along Y
rect_height = 0.1125 # along Z

trap_long_base = rect_length  # 0.525 (matches rectangle length)
trap_short_base = 0.3         # along X
trap_height = rect_height     # along Z (height of trapezium)
trap_extrude = rect_width     # along Y (matches rectangle width)

# 1. Create rectangular block base
block = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# 2. Create trapezium profile sketch - the smaller base flush to one long edge of the rectangle
# We'll sketch the trapezium in the XZ plane and extrude it along Y
# Place the sketch so its small base is flush with the rectangle's long edge at Y = -rect_width/2
#
# Trapezium vertices (in its local 2D XZ plane):
# (x0, z0): left of small base
# (x1, z0): right of small base
# (x2, z1): right of long base
# (x3, z1): left of long base
#
# Place the small base at Z=0, long base at Z=trap_height
# Center the long base at X=0, so its ends are ±trap_long_base/2
# The small base is shorter, so its ends are ±trap_short_base/2

trap_points = [
    (-trap_short_base/2, 0),                    # left of short base at Z=0
    ( trap_short_base/2, 0),                    # right of short base at Z=0
    ( trap_long_base/2, trap_height),           # right of long base at Z=height
    (-trap_long_base/2, trap_height),           # left of long base at Z=height
]

# 3. Position the trapezium so its short base is flush with the rectangle's long edge at Y = -rect_width/2
# The trapezium's extrusion is along Y, so we will extrude by rect_width.
# Center the trapezium in X (to match rectangle), and place its small base at Z=0.

# To align:
# - Extrude along Y by rect_width
# - Place the trapezium at Y = -rect_width/2 (aligns starting face with rectangle's bottom Y)
# - Place the trapezium in X so it matches the rectangle's length (centered)
# - Place in Z so the small base is at Z=0

trapezium = (
    cq.Workplane("XZ")
    .polyline(trap_points).close()
    .extrude(trap_extrude)
    .translate((0, -rect_width/2, 0))
)

# 4. Union the block and the trapezium
result = block.union(trapezium)

# Export as STL
result.val().exportStl("MCTS.stl")