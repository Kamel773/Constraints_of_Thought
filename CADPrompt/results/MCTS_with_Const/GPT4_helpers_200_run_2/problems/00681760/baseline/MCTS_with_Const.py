import cadquery as cq

# Dimensions
rect_length = 0.525
rect_width = 0.75
rect_height = 0.1125
trap_long_base = 0.525
trap_short_base = 0.3
trap_height = 0.1125

# Create base rectangle, centered on XY
base = cq.Workplane('XY').box(rect_length, rect_width, rect_height)

# Compute positions for trapezium profile
# The rectangle's top face is at Z = +rect_height/2
# Place smaller base of trapezium flush with +X long edge (X = +rect_length/2)
# Trapezium is extruded along Y by rect_width, same as base

# Y coordinates for extrude: from -rect_width/2 to +rect_width/2
# Trapezium profile points (in XZ, at Y = -rect_width/2 for sketch)
# Place small base at X = +rect_length/2, Z = +rect_height/2
trap_z0 = rect_height/2     # Bottom of trapezium, on top face of rectangle
trap_z1 = trap_z0 + trap_height
x_long_left = -trap_long_base/2
x_long_right = trap_long_base/2
x_short_left = -trap_short_base/2
x_short_right = trap_short_base/2

# Since the shorter base must be flush with +X long edge, we need to offset the profile
# Place the shorter base at X = +rect_length/2
# So the short base runs from X = +rect_length/2 - trap_short_base/2 to X = +rect_length/2 + trap_short_base/2
short_base_x0 = rect_length/2 - trap_short_base/2
short_base_x1 = rect_length/2 + trap_short_base/2
# The longer base (top of trapezium) is parallel, above by trap_height
long_base_x0 = rect_length/2 - trap_long_base/2
long_base_x1 = rect_length/2 + trap_long_base/2

# Sketch the trapezium on the top face, at Y = -rect_width/2
# (We will extrude along Y to +rect_width/2)
trapezium_profile = [
    (short_base_x0, trap_z0),
    (short_base_x1, trap_z0),
    (long_base_x1, trap_z1),
    (long_base_x0, trap_z1)
]

# Create the trapezium solid by extruding it along Y
trap = (
    cq.Workplane('XZ')
    .moveTo(trapezium_profile[0][0], trapezium_profile[0][1])
    .lineTo(trapezium_profile[1][0], trapezium_profile[1][1])
    .lineTo(trapezium_profile[2][0], trapezium_profile[2][1])
    .lineTo(trapezium_profile[3][0], trapezium_profile[3][1])
    .close()
    .extrude(rect_width)
)

# The extrusion by default starts at Y=0. We want it to go from Y=-rect_width/2 to Y=+rect_width/2 (same as base)
# So move the trapezium solid by Y = -rect_width/2
trap = trap.translate((0, -rect_width/2, 0))

# Combine the base and the trapezium
result = base.union(trap)

result.val().exportStl("MCTS_with_Const.stl")
