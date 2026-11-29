import cadquery as cq

# Parameters
cyl_diameter = 0.955953
cyl_width = 0.295686
trapezium_base = 0.163062
trapezium_top = 0.163062  # Isosceles, so equal to base
trapezium_height = cyl_diameter - 0.698688  # 0.257265 units

# Calculate positions
circle_radius = cyl_diameter / 2
# Trapezium is to be cut from the 'top' of the circle, i.e., positive Y direction
# Place the lower base of the trapezium at the circle's top edge (y = +radius)
# The top base is parallel above it by the trapezium height
# Since the base and top are equal, the trapezium is a rectangle
trap_half_base = trapezium_base / 2
trap_half_top = trapezium_top / 2
trap_y0 = circle_radius  # y of base (on circle's top edge)
trap_y1 = circle_radius - trapezium_height  # y of top (lower by height)

# Vertices of the trapezium (clockwise)
# Lower left, lower right, upper right, upper left
trap_pts = [
    (-trap_half_base, trap_y0),
    ( trap_half_base, trap_y0),
    ( trap_half_top,  trap_y1),
    (-trap_half_top,  trap_y1)
]

# 1. Extrude the circle to make a solid
solid = cq.Workplane("XY").circle(circle_radius).extrude(cyl_width)

# 2. Make the trapezium (rectangle here), extrude through the solid
trapezium = (
    cq.Workplane("XY")
    .polyline(trap_pts)
    .close()
    .extrude(cyl_width + 1e-2)  # Ensure it passes through the cylinder
)

# 3. Cut the trapezium from the solid
result = solid.cut(trapezium)

# 4. Translate by (0, width/2, -0.272116)
result = result.translate((0, cyl_width/2, -0.272116))

# 5. Export as STL
result.val().exportStl("MCTS.stl")