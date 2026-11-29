import cadquery as cq

# Dimensions
rect_length = 0.525
rect_width = 0.75
rect_height = 0.1125
trap_long_base = rect_length  # 0.525
trap_short_base = 0.3
trap_height = rect_height      # 0.1125
extrude_width = rect_width    # 0.75

# Base rectangle, centered at origin
base = cq.Workplane("XY").box(rect_length, rect_width, rect_height)

# Define the coordinates for the trapezium profile:
# We'll sketch on the +Z face of the rectangle, with the X axis along the long side (length).
# Place the shorter base of the trapezium flush with the +X edge of the rectangle, centered along Y.
# The trapezium will be extruded along +Y for the specified width

# Short base (0.3) is attached to the +X edge of the rectangle
# Long base (0.525) is on the -X side
x0 = rect_length / 2  # +X edge
x1 = -rect_length / 2 # -X edge
short_half = trap_short_base / 2
long_half = trap_long_base / 2
trap_z0 = rect_height / 2  # top of the base rectangle

# Y spans from -rect_width/2 to +rect_width/2, so center the profile on Y=0
# We'll sketch the trapezium at Y=0, then extrude symmetrically

# Trapezium points (in XY plane):
# 1. (x0 - short_base/2, 0)
# 2. (x0 + short_base/2, 0)
# 3. (x1 + long_base/2, -trap_height)
# 4. (x1 - long_base/2, -trap_height)

# But for CadQuery, we sketch in local XY; so define a workplane on the top face, aligned to the +X edge.

# Create the trapezium as a 2D wire
trap_profile = (
    cq.Workplane("XY")
    .moveTo(x0 - short_half, rect_width/2)
    .lineTo(x0 + short_half, rect_width/2)
    .lineTo(x1 + long_half, rect_width/2 - trap_height)
    .lineTo(x1 - long_half, rect_width/2 - trap_height)
    .close()
)

# Extrude the trapezium profile down the -Z direction to match the block height (so it sits on top of the block)
trap_solid = trap_profile.extrude(-rect_height)

# Combine base and trapezium solid
result = base.union(trap_solid)

result.val().exportStl("MCTS_with_Const.stl")