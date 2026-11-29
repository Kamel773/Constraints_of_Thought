import cadquery as cq

# Parameters
diameter = 0.955953
width = 0.295686
trapezium_base = 0.163062
trapezium_top = 0.163062  # Top length same as base length
offset = 0.698688
trapezium_height = diameter - offset

# Create base circle and immediately extrude to get a solid
result = cq.Workplane("XY").circle(diameter / 2).extrude(width)

# Coordinates for trapezium (isosceles, both base and top equal)
# Place the base centered at the top of the circle
y_top = diameter / 2
x_left = -trapezium_base / 2
x_right = trapezium_base / 2
y_bottom = y_top - trapezium_height

# The trapezium is a rectangle here since base == top
trapezium_pts = [
    (x_left, y_top),            # Top left
    (x_right, y_top),           # Top right
    (x_right, y_bottom),        # Bottom right
    (x_left, y_bottom)          # Bottom left
]

# Build the trapezium as a thin solid to cut
remove_trap = (
    cq.Workplane("XY")
      .polyline(trapezium_pts)
      .close()
      .extrude(width * 2)  # Must extrude through the entire cylinder
)

# Cut the trapezium-shaped prism from the solid cylinder
result = result.cut(remove_trap)

# Translate as specified
result = result.translate((0, width/2, -0.272116))

# Export
result.val().exportStl("CoT_RS.stl")
