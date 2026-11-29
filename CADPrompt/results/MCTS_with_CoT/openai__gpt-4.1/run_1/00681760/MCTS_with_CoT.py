import cadquery as cq

# Rectangle base dimensions
rect_length = 0.525
rect_width = 0.75
rect_height = 0.1125

# Trapezium dimensions
trap_long_base = 0.525
trap_short_base = 0.3
trap_height = 0.1125
trap_extrude = rect_width

# Create rectangular base centered at origin
base = cq.Workplane('XY').box(rect_length, rect_width, rect_height)

# Define the XY position for the trapezium sketch
# Place the trapezium on top of the base, so sketch at z = rect_height/2
trap_sketch_z = rect_height / 2

# Trapezium sketch:
# The longer base (0.525) is at y = 0, the shorter base (0.3) is at y = -trap_height
# The shorter base is attached to one long edge of the rectangle (let's use the +X edge, i.e., at x = +rect_length/2)
# To keep everything centered, we place the long base centered on x=0
def trapezium_points():
    half_long = trap_long_base / 2
    half_short = trap_short_base / 2
    return [
        (-half_long, 0),                  # Left point of long base
        (half_long, 0),                   # Right point of long base
        (half_short, -trap_height),       # Right point of short base
        (-half_short, -trap_height)       # Left point of short base
    ]

# The trapezium must be attached so its short base is aligned flush with one long edge of the rectangle
# Since the rectangle is centered, its top face is at z = +rect_height/2
# Place the trapezium so its short base is at z = +rect_height/2
# The trapezium sketch will be in XZ plane; so we need to extrude along Y
# But requirement says extrude by the rectangle's width, i.e., along Y by 0.75 units
# So the trapezium is placed at y = +rect_width/2 (front edge), and extruded along -Y

# Build the trapezium solid
tp = (
    cq.Workplane('XZ')
    .workplane(origin=(0, trap_sketch_z, rect_width/2))
    .polyline(trapezium_points())
    .close()
    .extrude(-rect_width)
)

# Combine the rectangle base and the inverted trapezoidal prism
result = base.union(tp)

result.val().exportStl("MCTS_with_CoT.stl")