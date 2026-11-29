import cadquery as cq

# Base rectangle dimensions
length = 0.525
width = 0.75
rect_height = 0.1125

# Trapezium dimensions
trap_long_base = length
trap_short_base = 0.3
trap_height = rect_height

# Create the base rectangular block
base = cq.Workplane('XY').box(length, width, rect_height)

# Trapezium profile coordinates (2D sketch in XZ plane)
# Place the shorter base flush with the positive X edge of the rectangle (centered along Y)
# Rectangle center is at (0,0,rect_height/2)
# The longer base of the trapezium will be above the rectangle
# Trapezium will be extruded along Y (width direction)

# Y offset to center the prism extrusion over base
prism_y_offset = 0  # the prism will be centered on Y, same as the base

# X position of the rectangle's positive long edge (where the short base attaches)
rect_x_edge = length / 2

# Trapezium vertices (relative to the base center):
# Start at lower left (short base), counter-clockwise
# 1. Lower left: (rect_x_edge - trap_short_base/2, rect_height, 0)
# 2. Lower right: (rect_x_edge + trap_short_base/2, rect_height, 0)
# 3. Upper right: (rect_x_edge + trap_long_base/2, rect_height + trap_height, 0)
# 4. Upper left: (rect_x_edge - trap_long_base/2, rect_height + trap_height, 0)

trap_profile = [
    (rect_x_edge - trap_short_base/2, rect_height),
    (rect_x_edge + trap_short_base/2, rect_height),
    (rect_x_edge + trap_long_base/2, rect_height + trap_height),
    (rect_x_edge - trap_long_base/2, rect_height + trap_height)
]

# Construct the trapezium as a wire in XZ plane, then extrude along Y
trapezium = (
    cq.Workplane('XY')
    .moveTo(trap_profile[0][0], trap_profile[0][1])
    .lineTo(trap_profile[1][0], trap_profile[1][1])
    .lineTo(trap_profile[2][0], trap_profile[2][1])
    .lineTo(trap_profile[3][0], trap_profile[3][1])
    .close()
    .extrude(width)
)

# Combine the base and the extruded trapezium
result = base.union(trapezium)

result.val().exportStl("MCTS_with_Const.stl")
