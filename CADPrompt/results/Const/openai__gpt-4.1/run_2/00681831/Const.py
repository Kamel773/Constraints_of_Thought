import cadquery as cq

# Parameters
diameter = 0.955953
width = 0.295686  # cylinder height
trapezium_base = 0.163062
trapezium_top = 0.163062
trapezium_height = diameter - 0.698688

# 1. Draw the base circle sketch
sketch = cq.Workplane("XY").circle(diameter / 2)

# 2. Define the points for the trapezium (isosceles, base == top)
# Center the base at the top of the circle (y = +diameter/2)
# The trapezium is vertical, so the base is at y = +diameter/2, and the top is above (along +y) by trapezium_height
# All in sketch (2D) coordinates
base_y = diameter / 2
base_left = -trapezium_base / 2
base_right = trapezium_base / 2

top_y = base_y + trapezium_height
# Since base == top, top_left = base_left, top_right = base_right
top_left = base_left
top_right = base_right

trapezium_pts = [
    (base_left, base_y),
    (base_right, base_y),
    (top_right, top_y),
    (top_left, top_y)
]

# 3. Make a face for the trapezium to use as the cutter
trapezium = cq.Workplane("XY").polyline(trapezium_pts).close().extrude(width * 2)

# 4. Extrude the base circle to cylinder height
result = sketch.extrude(width)

# 5. Cut the extruded trapezium from the cylinder
result = result.cut(trapezium)

# 6. Translate by (0, width/2, -0.272116)
result = result.translate((0, width / 2, -0.272116))

# 7. Export
result.val().exportStl("Const.stl")