import cadquery as cq
# Dimensions
rect_length = 0.525
rect_width = 0.75
rect_height = 0.1125
trap_long_base = rect_length
trap_short_base = 0.3
trap_height = rect_height
# Create base rectangle block, centered at origin
base = cq.Workplane('XY').box(rect_length, rect_width, rect_height)
# Trapezium profile points (2D), start at (0,0)
# The shorter base rests flush on the right edge of the rectangle (X = rect_length/2)
# Trapezium is 'inverted': longer base at top, shorter at bottom
p0 = (rect_length/2 - trap_short_base/2, rect_height/2)      # bottom left
p1 = (rect_length/2 + trap_short_base/2, rect_height/2)      # bottom right
p2 = (rect_length/2 + trap_long_base/2, rect_height/2 + trap_height)  # top right
p3 = (rect_length/2 - trap_long_base/2, rect_height/2 + trap_height)  # top left
trap_profile = [p0, p1, p2, p3]
# Sketch trapezium on right face ('YZ' plane at X = rect_length/2)
trap = (
    cq.Workplane('YZ')
    .workplane(offset=rect_length/2)
    .polyline(trap_profile + [p0])
    .close()
    .extrude(rect_width)
)
# Move the trapezium so its bottom (short base) sits flush with the top of the rectangle
# The right face of the rectangle is at X=rect_length/2, and the rectangle top is at Z=rect_height/2
trap = trap.translate((0, -rect_width/2, rect_height/2))
# Combine base and trapezium
result = base.union(trap)
result.val().exportStl("MCTS_with_Const.stl")