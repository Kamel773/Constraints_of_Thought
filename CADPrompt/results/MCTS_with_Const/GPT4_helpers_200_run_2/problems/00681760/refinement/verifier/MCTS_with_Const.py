import cadquery as cq

# The checker is correct: the previous code created two solids (not fused), and the trapezium tier's top face was the wrong size (should be the short base, not the long base).

# Dimensions
rect_length = 0.525
rect_width = 0.75
rect_height = 0.1125
trap_long_base = 0.525
trap_short_base = 0.3
trap_height = 0.1125

# Create the rectangular base, centered on XY plane at Z=0
base = cq.Workplane('XY').box(rect_length, rect_width, rect_height)

# The top face of the rectangle is at Z=+rect_height/2
# Construct the trapezium profile so that its SHORTER base is flush with the +X long edge of the rectangle, sitting on top of it.
# The trapezium's height is in +Z
# The trapezium's short base is at Z=rect_height/2, its long base is at Z=rect_height/2+trap_height

# Short base (lower edge of trapezium, on top of rectangle) at X from (rect_length/2 - trap_short_base/2) to (rect_length/2 + trap_short_base/2)
short_base_x0 = rect_length/2 - trap_short_base/2
short_base_x1 = rect_length/2 + trap_short_base/2
trap_z0 = rect_height/2

# Long base (upper edge of trapezium) at X from (rect_length/2 - trap_long_base/2) to (rect_length/2 + trap_long_base/2)
long_base_x0 = rect_length/2 - trap_long_base/2
long_base_x1 = rect_length/2 + trap_long_base/2
trap_z1 = rect_height/2 + trap_height

# Trapezium profile points, starting at lower left and going CCW
trapezium_profile = [
    (short_base_x0, trap_z0),  # lower left
    (short_base_x1, trap_z0),  # lower right
    (long_base_x1, trap_z1),   # upper right
    (long_base_x0, trap_z1)    # upper left
]

# Sketch the trapezium profile on the XZ plane at Y = -rect_width/2 (so when extruded along Y by rect_width, it is centered with the rectangle)
trap = (
    cq.Workplane('XZ')
    .moveTo(trapezium_profile[0][0], trapezium_profile[0][1])
    .lineTo(trapezium_profile[1][0], trapezium_profile[1][1])
    .lineTo(trapezium_profile[2][0], trapezium_profile[2][1])
    .lineTo(trapezium_profile[3][0], trapezium_profile[3][1])
    .close()
    .extrude(rect_width)
)
# The default extrusion runs from Y=0 to Y=+rect_width; shift so it covers from Y=-rect_width/2 to Y=+rect_width/2
trap = trap.translate((0, -rect_width/2, 0))

# Fuse the base and the tier
result = base.union(trap)

result.val().exportStl("MCTS_with_Const.stl")
